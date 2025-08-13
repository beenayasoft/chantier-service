from django.core.management.base import BaseCommand
from django.db import connection
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Vide complètement la base de données et recrée la structure'

    def add_arguments(self, parser):
        parser.add_argument(
            '--confirm',
            action='store_true',
            help='Confirmer la suppression de toutes les données',
        )

    def handle(self, *args, **options):
        if not options['confirm']:
            self.stdout.write(
                self.style.WARNING(
                    '⚠️  ATTENTION: Cette commande va SUPPRIMER TOUTES LES DONNÉES !\n'
                    'Pour confirmer, ajoutez --confirm'
                )
            )
            return

        self.stdout.write("🗑️  Suppression de toutes les données...")

        with connection.cursor() as cursor:
            # Désactiver les contraintes de clés étrangères
            cursor.execute("SET foreign_key_checks = 0;" if 'mysql' in connection.vendor else "")
            
            # Récupérer toutes les tables
            if 'postgresql' in connection.vendor:
                cursor.execute("""
                    SELECT tablename FROM pg_tables 
                    WHERE schemaname = 'public' 
                    AND tablename NOT LIKE 'django_%'
                """)
            else:
                cursor.execute("SHOW TABLES")
            
            tables = cursor.fetchall()
            
            # Supprimer le contenu de chaque table
            for table in tables:
                table_name = table[0]
                try:
                    if 'postgresql' in connection.vendor:
                        cursor.execute(f'TRUNCATE TABLE "{table_name}" RESTART IDENTITY CASCADE')
                    else:
                        cursor.execute(f'TRUNCATE TABLE `{table_name}`')
                    self.stdout.write(f"  ✅ Table {table_name} vidée")
                except Exception as e:
                    self.stdout.write(f"  ❌ Erreur pour {table_name}: {e}")
            
            # Réactiver les contraintes
            cursor.execute("SET foreign_key_checks = 1;" if 'mysql' in connection.vendor else "")

        self.stdout.write("🔄 Recréation de la structure...")
        
        # Supprimer les migrations (sauf __init__.py)
        import os
        import glob
        
        apps = ['core', 'sites', 'planning', 'budget', 'resources', 'journal']
        for app in apps:
            migrations_dir = f"{app}/migrations"
            if os.path.exists(migrations_dir):
                migration_files = glob.glob(f"{migrations_dir}/[0-9]*.py")
                for file in migration_files:
                    os.remove(file)
                    self.stdout.write(f"  🗑️  Supprimé: {file}")

        # Recréer les migrations
        call_command('makemigrations')
        
        # Appliquer les migrations
        call_command('migrate_schemas', '--shared')
        call_command('migrate_schemas')
        
        self.stdout.write("🎉 Base de données réinitialisée avec succès !")