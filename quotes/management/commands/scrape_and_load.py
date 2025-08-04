# D:\HWPW10\quotes\management\commands\scrape_and_load.py

from django.core.management.base import BaseCommand
import subprocess
import os
import sys


class Command(BaseCommand):
    """
    A Django management command to run the scraping script.
    """
    help = 'Runs the scraping script to load quotes and authors into the database.'

    def handle(self, *args, **options):
        """
        The main logic of the command.
        It calls the scraping_script.py using a subprocess.
        """
        self.stdout.write(self.style.SUCCESS('Starting the scraping script...'))

        # Get the directory of the current command file
        command_dir = os.path.dirname(os.path.abspath(__file__))
        # Construct the path to the scraping script
        script_path = os.path.join(command_dir, '..', '..', 'scraping_script.py')

        # Use the same Python interpreter that is running the Django server
        # This ensures the script has access to the same virtual environment packages
        python_executable = sys.executable

        try:
            # Execute the scraping script using subprocess with the correct Python interpreter
            subprocess.run([python_executable, script_path], check=True)
            self.stdout.write(self.style.SUCCESS('Successfully ran the scraping script.'))
        except subprocess.CalledProcessError as e:
            self.stdout.write(self.style.ERROR(f'Error running scraping script: {e}'))
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'Scraping script not found at {script_path}. Please check the path.'))
