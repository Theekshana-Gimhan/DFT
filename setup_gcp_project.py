#!/usr/bin/env python3
"""
GCP Project Setup and API Key Generator for DTF Printing Tool
Automates the creation of a new GCP project and generates API keys for Gemini AI integration.

Requirements:
- Google Cloud CLI (gcloud) installed and authenticated
- Python 3.6+
- Active Google Cloud account with billing enabled

Usage:
    python setup_gcp_project.py --project-name my-dtf-project
    python setup_gcp_project.py --project-name my-dtf-project --project-id custom-project-id-123
    python setup_gcp_project.py --interactive
"""

import subprocess
import json
import os
import sys
import argparse
import time
import random
import string
from pathlib import Path
from typing import Optional, Dict, List

class Colors:
    """ANSI color codes for terminal output"""
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'

class GCPProjectSetup:
    def __init__(self, project_name: str, project_id: Optional[str] = None):
        self.project_name = project_name
        self.project_id = project_id or self._generate_project_id(project_name)
        self.service_account_name = "dtf-gemini-service"
        self.service_account_email = f"{self.service_account_name}@{self.project_id}.iam.gserviceaccount.com"
        self.key_file_path = f"./gcp-credentials-{self.project_id}.json"
        
        # Required APIs for Gemini AI
        self.required_apis = [
            "aiplatform.googleapis.com",      # AI Platform API
            "generativeai.googleapis.com",   # Generative AI API  
            "compute.googleapis.com",         # Compute Engine API
            "cloudresourcemanager.googleapis.com",  # Resource Manager API
            "serviceusage.googleapis.com",    # Service Usage API
            "iam.googleapis.com"              # Identity and Access Management API
        ]
        
        # Required IAM roles
        self.required_roles = [
            "roles/aiplatform.user",
            "roles/ml.developer",
            "roles/serviceusage.serviceUsageConsumer"
        ]

    def _generate_project_id(self, name: str) -> str:
        """Generate a valid GCP project ID from project name"""
        # Convert to lowercase, replace spaces/special chars with hyphens
        clean_name = ''.join(c if c.isalnum() else '-' for c in name.lower())
        clean_name = clean_name.strip('-')
        
        # Add random suffix to ensure uniqueness
        suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
        project_id = f"{clean_name}-{suffix}"
        
        # Ensure it meets GCP requirements (6-30 chars, starts with letter)
        if not project_id[0].isalpha():
            project_id = f"dtf-{project_id}"
        
        return project_id[:30]  # Max 30 characters

    def print_status(self, message: str, status: str = "INFO"):
        """Print colored status messages"""
        colors = {
            "INFO": Colors.BLUE,
            "SUCCESS": Colors.GREEN, 
            "WARNING": Colors.YELLOW,
            "ERROR": Colors.RED,
            "STEP": Colors.CYAN
        }
        color = colors.get(status, Colors.WHITE)
        print(f"{color}{Colors.BOLD}[{status}]{Colors.END} {message}")

    def run_command(self, command: List[str], capture_output: bool = True) -> subprocess.CompletedProcess:
        """Execute a shell command and return the result"""
        try:
            self.print_status(f"Running: {' '.join(command)}")
            
            if capture_output:
                result = subprocess.run(
                    command, 
                    capture_output=True, 
                    text=True, 
                    check=True
                )
            else:
                result = subprocess.run(command, check=True)
                
            return result
        except subprocess.CalledProcessError as e:
            self.print_status(f"Command failed: {e}", "ERROR")
            if hasattr(e, 'stderr') and e.stderr:
                self.print_status(f"Error output: {e.stderr}", "ERROR")
            raise

    def check_prerequisites(self) -> bool:
        """Check if gcloud CLI is installed and user is authenticated"""
        self.print_status("Checking prerequisites...", "STEP")
        
        # Check if gcloud is installed
        try:
            result = self.run_command(["gcloud", "version"])
            self.print_status("✓ Google Cloud CLI is installed", "SUCCESS")
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.print_status("Google Cloud CLI not found. Please install it first:", "ERROR")
            self.print_status("https://cloud.google.com/sdk/docs/install", "INFO")
            return False

        # Check if user is authenticated
        try:
            result = self.run_command(["gcloud", "auth", "list", "--format=json"])
            accounts = json.loads(result.stdout)
            active_account = next((acc for acc in accounts if acc.get('status') == 'ACTIVE'), None)
            
            if not active_account:
                self.print_status("No active Google Cloud authentication found.", "ERROR")
                self.print_status("Please run: gcloud auth login", "INFO")
                return False
            
            self.print_status(f"✓ Authenticated as: {active_account['account']}", "SUCCESS")
        except Exception as e:
            self.print_status(f"Failed to check authentication: {e}", "ERROR")
            return False

        # Check if billing is enabled (try to list billing accounts)
        try:
            result = self.run_command(["gcloud", "beta", "billing", "accounts", "list", "--format=json"])
            billing_accounts = json.loads(result.stdout)
            if not billing_accounts:
                self.print_status("No billing accounts found. Please set up billing in GCP Console.", "WARNING")
                self.print_status("https://console.cloud.google.com/billing", "INFO")
            else:
                self.print_status("✓ Billing accounts available", "SUCCESS")
        except Exception:
            self.print_status("Could not check billing status", "WARNING")

        return True

    def create_project(self) -> bool:
        """Create a new GCP project"""
        self.print_status(f"Creating GCP project: {self.project_id}", "STEP")
        
        try:
            # Create the project
            self.run_command([
                "gcloud", "projects", "create", self.project_id,
                "--name", self.project_name,
                "--format=json"
            ])
            
            self.print_status(f"✓ Project created: {self.project_id}", "SUCCESS")
            
            # Set as active project
            self.run_command(["gcloud", "config", "set", "project", self.project_id])
            self.print_status(f"✓ Active project set to: {self.project_id}", "SUCCESS")
            
            return True
            
        except subprocess.CalledProcessError as e:
            if "already exists" in str(e.stderr):
                self.print_status(f"Project {self.project_id} already exists. Using existing project.", "WARNING")
                self.run_command(["gcloud", "config", "set", "project", self.project_id])
                return True
            else:
                self.print_status(f"Failed to create project: {e}", "ERROR")
                return False

    def link_billing_account(self) -> bool:
        """Link a billing account to the project"""
        self.print_status("Linking billing account to project...", "STEP")
        
        try:
            # Get available billing accounts
            result = self.run_command(["gcloud", "beta", "billing", "accounts", "list", "--format=json"])
            billing_accounts = json.loads(result.stdout)
            
            if not billing_accounts:
                self.print_status("No billing accounts available. Please set up billing first.", "ERROR")
                return False
            
            # Use the first available billing account
            billing_account_id = billing_accounts[0]['name'].split('/')[-1]
            
            # Link billing account to project
            self.run_command([
                "gcloud", "beta", "billing", "projects", "link", self.project_id,
                "--billing-account", billing_account_id
            ])
            
            self.print_status(f"✓ Billing account linked: {billing_account_id}", "SUCCESS")
            return True
            
        except Exception as e:
            self.print_status(f"Failed to link billing account: {e}", "WARNING")
            self.print_status("You may need to link billing manually in the GCP Console", "INFO")
            return False

    def enable_apis(self) -> bool:
        """Enable required APIs for Gemini AI"""
        self.print_status("Enabling required APIs...", "STEP")
        
        for api in self.required_apis:
            try:
                self.print_status(f"Enabling {api}...")
                self.run_command([
                    "gcloud", "services", "enable", api,
                    "--project", self.project_id
                ])
                self.print_status(f"✓ Enabled {api}", "SUCCESS")
                time.sleep(2)  # Small delay to avoid rate limits
                
            except subprocess.CalledProcessError as e:
                self.print_status(f"Failed to enable {api}: {e}", "ERROR")
                return False
        
        self.print_status("✓ All required APIs enabled", "SUCCESS")
        return True

    def create_service_account(self) -> bool:
        """Create a service account for API access"""
        self.print_status("Creating service account...", "STEP")
        
        try:
            # Create service account
            self.run_command([
                "gcloud", "iam", "service-accounts", "create", self.service_account_name,
                "--display-name", "DTF Gemini AI Service Account",
                "--description", "Service account for DTF printing tool Gemini AI integration",
                "--project", self.project_id
            ])
            
            self.print_status(f"✓ Service account created: {self.service_account_name}", "SUCCESS")
            
            # Add required roles to service account
            for role in self.required_roles:
                try:
                    self.run_command([
                        "gcloud", "projects", "add-iam-policy-binding", self.project_id,
                        "--member", f"serviceAccount:{self.service_account_email}",
                        "--role", role
                    ])
                    self.print_status(f"✓ Added role: {role}", "SUCCESS")
                except Exception as e:
                    self.print_status(f"Warning: Could not add role {role}: {e}", "WARNING")
            
            return True
            
        except subprocess.CalledProcessError as e:
            if "already exists" in str(e.stderr):
                self.print_status("Service account already exists. Using existing account.", "WARNING")
                return True
            else:
                self.print_status(f"Failed to create service account: {e}", "ERROR")
                return False

    def generate_api_key(self) -> bool:
        """Generate and download API key file"""
        self.print_status("Generating API key file...", "STEP")
        
        try:
            # Create and download service account key
            self.run_command([
                "gcloud", "iam", "service-accounts", "keys", "create", self.key_file_path,
                "--iam-account", self.service_account_email,
                "--project", self.project_id
            ])
            
            self.print_status(f"✓ API key file created: {self.key_file_path}", "SUCCESS")
            
            # Set environment variable
            abs_key_path = os.path.abspath(self.key_file_path)
            os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = abs_key_path
            
            self.print_status(f"✓ Environment variable set: GOOGLE_APPLICATION_CREDENTIALS", "SUCCESS")
            
            return True
            
        except subprocess.CalledProcessError as e:
            self.print_status(f"Failed to generate API key: {e}", "ERROR")
            return False

    def test_api_access(self) -> bool:
        """Test if the API key works with Gemini AI"""
        self.print_status("Testing API access...", "STEP")
        
        try:
            # Try to list available models to test access
            result = self.run_command([
                "gcloud", "ai", "models", "list",
                "--region=us-central1",
                "--project", self.project_id,
                "--format=json"
            ])
            
            self.print_status("✓ API access test successful", "SUCCESS")
            return True
            
        except Exception as e:
            self.print_status(f"API access test failed: {e}", "WARNING")
            self.print_status("This might be normal for new projects. Try again in a few minutes.", "INFO")
            return False

    def create_environment_file(self) -> None:
        """Create a .env file with the necessary configuration"""
        env_content = f"""# GCP Configuration for DTF Printing Tool
# Generated on {time.strftime('%Y-%m-%d %H:%M:%S')}

# Project Information
GOOGLE_CLOUD_PROJECT={self.project_id}
GOOGLE_APPLICATION_CREDENTIALS={os.path.abspath(self.key_file_path)}

# Gemini AI Configuration
GEMINI_PROJECT_ID={self.project_id}
GEMINI_MODEL_NAME=gemini-1.5-flash
GEMINI_VISION_MODEL=gemini-1.5-pro-vision-latest

# Service Account
SERVICE_ACCOUNT_EMAIL={self.service_account_email}

# Setup Information
PROJECT_NAME={self.project_name}
CREATED_DATE={time.strftime('%Y-%m-%d')}
"""
        
        env_file_path = ".env"
        with open(env_file_path, 'w') as f:
            f.write(env_content)
        
        self.print_status(f"✓ Environment file created: {env_file_path}", "SUCCESS")

    def print_summary(self) -> None:
        """Print setup summary and next steps"""
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 GCP Project Setup Complete!{Colors.END}\n")
        
        print(f"{Colors.CYAN}Project Information:{Colors.END}")
        print(f"  Project Name: {Colors.WHITE}{self.project_name}{Colors.END}")
        print(f"  Project ID: {Colors.WHITE}{self.project_id}{Colors.END}")
        print(f"  Service Account: {Colors.WHITE}{self.service_account_email}{Colors.END}")
        print(f"  API Key File: {Colors.WHITE}{self.key_file_path}{Colors.END}")
        
        print(f"\n{Colors.CYAN}Next Steps:{Colors.END}")
        print(f"  1. {Colors.WHITE}Keep your API key file secure{Colors.END}")
        print(f"  2. {Colors.WHITE}Run your DTF tool: python bg_remover_gemini_pro.py{Colors.END}")
        print(f"  3. {Colors.WHITE}Check your GCP Console: https://console.cloud.google.com/home/dashboard?project={self.project_id}{Colors.END}")
        
        print(f"\n{Colors.YELLOW}Important Notes:{Colors.END}")
        print(f"  • {Colors.WHITE}APIs may take a few minutes to fully activate{Colors.END}")
        print(f"  • {Colors.WHITE}Monitor your usage and billing in GCP Console{Colors.END}")
        print(f"  • {Colors.WHITE}Never share your API key file publicly{Colors.END}")

    def setup_project(self) -> bool:
        """Main method to set up the entire GCP project"""
        print(f"{Colors.BLUE}{Colors.BOLD}=== GCP Project Setup for DTF Printing Tool ==={Colors.END}\n")
        
        # Check prerequisites
        if not self.check_prerequisites():
            return False
        
        # Create project
        if not self.create_project():
            return False
        
        # Link billing account
        self.link_billing_account()  # Continue even if this fails
        
        # Enable APIs
        if not self.enable_apis():
            return False
        
        # Create service account
        if not self.create_service_account():
            return False
        
        # Generate API key
        if not self.generate_api_key():
            return False
        
        # Test API access
        self.test_api_access()  # Continue even if this fails
        
        # Create environment file
        self.create_environment_file()
        
        # Print summary
        self.print_summary()
        
        return True

def interactive_setup():
    """Interactive setup mode"""
    print(f"{Colors.CYAN}{Colors.BOLD}=== Interactive GCP Project Setup ==={Colors.END}\n")
    
    print("Let's set up your GCP project for the DTF Printing Tool with Gemini AI!\n")
    
    # Get project name
    while True:
        project_name = input(f"{Colors.YELLOW}Enter your project name (e.g., 'My DTF Business'): {Colors.END}").strip()
        if project_name:
            break
        print(f"{Colors.RED}Please enter a valid project name.{Colors.END}")
    
    # Ask about custom project ID
    custom_id = input(f"{Colors.YELLOW}Enter custom project ID (optional, press Enter for auto-generated): {Colors.END}").strip()
    project_id = custom_id if custom_id else None
    
    # Confirm setup
    setup = GCPProjectSetup(project_name, project_id)
    print(f"\n{Colors.CYAN}Setup Configuration:{Colors.END}")
    print(f"  Project Name: {Colors.WHITE}{setup.project_name}{Colors.END}")
    print(f"  Project ID: {Colors.WHITE}{setup.project_id}{Colors.END}")
    
    confirm = input(f"\n{Colors.YELLOW}Proceed with setup? (y/N): {Colors.END}").strip().lower()
    if confirm not in ['y', 'yes']:
        print(f"{Colors.RED}Setup cancelled.{Colors.END}")
        return False
    
    return setup.setup_project()

def main():
    parser = argparse.ArgumentParser(
        description="Set up GCP project and API keys for DTF Printing Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python setup_gcp_project.py --project-name "My DTF Business"
  python setup_gcp_project.py --project-name "DTF Print Shop" --project-id dtf-shop-2024
  python setup_gcp_project.py --interactive
        """
    )
    
    parser.add_argument('--project-name', help='Name for the GCP project')
    parser.add_argument('--project-id', help='Custom project ID (optional)')
    parser.add_argument('--interactive', action='store_true', help='Run in interactive mode')
    parser.add_argument('--test-only', action='store_true', help='Only test prerequisites')
    
    args = parser.parse_args()
    
    try:
        if args.test_only:
            # Just test prerequisites
            setup = GCPProjectSetup("test", "test")
            success = setup.check_prerequisites()
            sys.exit(0 if success else 1)
        
        elif args.interactive:
            # Interactive mode
            success = interactive_setup()
            sys.exit(0 if success else 1)
        
        elif args.project_name:
            # Command line mode
            setup = GCPProjectSetup(args.project_name, args.project_id)
            success = setup.setup_project()
            sys.exit(0 if success else 1)
        
        else:
            # No arguments, show help and run interactive
            parser.print_help()
            print(f"\n{Colors.CYAN}No arguments provided. Starting interactive mode...{Colors.END}\n")
            success = interactive_setup()
            sys.exit(0 if success else 1)
            
    except KeyboardInterrupt:
        print(f"\n{Colors.RED}Setup interrupted by user.{Colors.END}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Colors.RED}Unexpected error: {e}{Colors.END}")
        sys.exit(1)

if __name__ == "__main__":
    main()
