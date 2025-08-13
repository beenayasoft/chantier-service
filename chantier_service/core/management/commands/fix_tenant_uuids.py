import uuid
from django.core.management.base import BaseCommand
from django.db import transaction
from core.models import Client


class Command(BaseCommand):
    help = 'Diagnostique et corrige les doublons d\'UUID dans les tenants'

    def add_arguments(self, parser):
        parser.add_argument(
            '--fix',
            action='store_true',
            help='Corriger automatiquement les doublons',
        )

    def handle(self, *args, **options):
        self.stdout.write("🔍 Diagnostic des UUID des tenants...")
        
        # Récupérer tous les clients
        clients = Client.objects.all()
        self.stdout.write(f"📊 Nombre total de clients: {clients.count()}")
        
        # Analyser les UUID
        uuid_counts = {}
        clients_with_null_uuid = []
        
        for client in clients:
            if client.tenant_uuid is None:
                clients_with_null_uuid.append(client)
            else:
                uuid_str = str(client.tenant_uuid)
                if uuid_str in uuid_counts:
                    uuid_counts[uuid_str].append(client)
                else:
                    uuid_counts[uuid_str] = [client]
        
        # Afficher les diagnostics
        self.stdout.write(f"❌ Clients avec UUID NULL: {len(clients_with_null_uuid)}")
        
        duplicates = {uuid_val: clients_list for uuid_val, clients_list in uuid_counts.items() if len(clients_list) > 1}
        self.stdout.write(f"🔴 UUID dupliqués: {len(duplicates)}")
        
        if duplicates:
            self.stdout.write("📋 Détail des doublons:")
            for uuid_val, clients_list in duplicates.items():
                self.stdout.write(f"  UUID {uuid_val}:")
                for client in clients_list:
                    self.stdout.write(f"    - {client.name} (ID: {client.id}, Schema: {client.schema_name})")
        
        if clients_with_null_uuid:
            self.stdout.write("📋 Clients sans UUID:")
            for client in clients_with_null_uuid:
                self.stdout.write(f"  - {client.name} (ID: {client.id}, Schema: {client.schema_name})")
        
        # Corriger si demandé
        if options['fix']:
            self.stdout.write("🔧 Correction des doublons...")
            self.fix_duplicates(clients_with_null_uuid, duplicates)
        else:
            self.stdout.write("💡 Pour corriger automatiquement, ajoutez --fix")

    def fix_duplicates(self, clients_with_null_uuid, duplicates):
        """Corrige les doublons d'UUID."""
        with transaction.atomic():
            # 1. Assigner des UUID uniques aux clients sans UUID
            for client in clients_with_null_uuid:
                new_uuid = uuid.uuid4()
                client.tenant_uuid = new_uuid
                client.save()
                self.stdout.write(f"✅ UUID assigné à {client.name}: {new_uuid}")
            
            # 2. Corriger les doublons en gardant le premier et régénérant les autres
            for uuid_val, clients_list in duplicates.items():
                self.stdout.write(f"🔧 Correction du doublon UUID {uuid_val}:")
                
                # Garder le premier, corriger les autres
                first_client = clients_list[0]
                self.stdout.write(f"  ✅ Gardé: {first_client.name} (ID: {first_client.id})")
                
                for client in clients_list[1:]:
                    new_uuid = uuid.uuid4()
                    client.tenant_uuid = new_uuid
                    client.save()
                    self.stdout.write(f"  🔄 Régénéré: {client.name} -> {new_uuid}")
            
            self.stdout.write("🎉 Correction terminée!")