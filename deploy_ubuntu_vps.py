#!/usr/bin/env python3
"""
PhantomNet C2 - Ubuntu 24.04 VPS Deployment Script
Automated deployment script for Ubuntu 24.04 VPS
"""

import os
import sys
import subprocess
import time
import json
import requests
from pathlib import Path

class UbuntuVPSDeployer:
    def __init__(self):
        self.install_commands = []
        self.setup_commands = []
        
    def run_command(self, command, description=""):
        """Run a shell command and handle errors"""
        print(f"🔄 {description}")
        print(f"   Running: {command}")
        
        try:
            result = subprocess.run(command, shell=True, check=True, 
                                  capture_output=True, text=True)
            print(f"✅ {description} - Success")
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"❌ {description} - Failed")
            print(f"   Error: {e.stderr}")
            return None
    
    def update_system(self):
        """Update Ubuntu system packages"""
        commands = [
            ("sudo apt update", "Updating package list"),
            ("sudo apt upgrade -y", "Upgrading system packages"),
            ("sudo apt autoremove -y", "Removing unused packages")
        ]
        
        for command, description in commands:
            if not self.run_command(command, description):
                return False
        return True
    
    def install_dependencies(self):
        """Install required system dependencies"""
        dependencies = [
            "python3", "python3-pip", "python3-venv", "git", "curl", "wget",
            "build-essential", "libssl-dev", "libffi-dev", "python3-dev",
            "nginx", "certbot", "python3-certbot-nginx", "ufw", "fail2ban"
        ]
        
        install_cmd = f"sudo apt install -y {' '.join(dependencies)}"
        return self.run_command(install_cmd, "Installing system dependencies")
    
    def setup_python_environment(self):
        """Set up Python virtual environment"""
        commands = [
            ("python3 -m venv phantom_env", "Creating Python virtual environment"),
            ("source phantom_env/bin/activate && pip install --upgrade pip", "Upgrading pip"),
            ("source phantom_env/bin/activate && pip install -r requirements.txt", "Installing Python dependencies")
        ]
        
        for command, description in commands:
            if not self.run_command(command, description):
                return False
        return True
    
    def generate_ssl_certificates(self):
        """Generate self-signed SSL certificates"""
        commands = [
            ("mkdir -p ssl", "Creating SSL directory"),
            ("openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes -subj '/CN=localhost'", "Generating SSL certificates")
        ]
        
        for command, description in commands:
            if not self.run_command(command, description):
                return False
        return True
    
    def setup_firewall(self):
        """Configure UFW firewall"""
        commands = [
            ("sudo ufw --force reset", "Resetting firewall"),
            ("sudo ufw default deny incoming", "Setting default deny incoming"),
            ("sudo ufw default allow outgoing", "Setting default allow outgoing"),
            ("sudo ufw allow ssh", "Allowing SSH"),
            ("sudo ufw allow 80/tcp", "Allowing HTTP"),
            ("sudo ufw allow 443/tcp", "Allowing HTTPS"),
            ("sudo ufw allow 8443/tcp", "Allowing C2 server port"),
            ("sudo ufw allow 5000/tcp", "Allowing admin panel port"),
            ("sudo ufw --force enable", "Enabling firewall")
        ]
        
        for command, description in commands:
            if not self.run_command(command, description):
                return False
        return True
    
    def setup_fail2ban(self):
        """Configure fail2ban for security"""
        commands = [
            ("sudo systemctl enable fail2ban", "Enabling fail2ban"),
            ("sudo systemctl start fail2ban", "Starting fail2ban")
        ]
        
        for command, description in commands:
            if not self.run_command(command, description):
                return False
        return True
    
    def create_systemd_service(self, service_name, script_path, description):
        """Create systemd service file"""
        service_content = f"""[Unit]
Description={description}
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory={os.getcwd()}
ExecStart={script_path}
Restart=always
RestartSec=10
Environment=PATH={os.getcwd()}/phantom_env/bin

[Install]
WantedBy=multi-user.target
"""
        
        service_file = f"/etc/systemd/system/{service_name}.service"
        
        try:
            with open(f"{service_name}.service", 'w') as f:
                f.write(service_content)
            
            self.run_command(f"sudo cp {service_name}.service {service_file}", f"Creating {service_name} service")
            self.run_command("sudo systemctl daemon-reload", "Reloading systemd")
            self.run_command(f"sudo systemctl enable {service_name}", f"Enabling {service_name}")
            return True
        except Exception as e:
            print(f"❌ Failed to create {service_name} service: {e}")
            return False
    
    def setup_nginx_proxy(self):
        """Set up Nginx reverse proxy"""
        nginx_config = """
server {
    listen 80;
    server_name _;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /c2/ {
        proxy_pass https://127.0.0.1:8443/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_ssl_verify off;
    }
}
"""
        
        try:
            with open("phantom_c2_nginx.conf", 'w') as f:
                f.write(nginx_config)
            
            self.run_command("sudo cp phantom_c2_nginx.conf /etc/nginx/sites-available/phantom_c2", "Creating Nginx config")
            self.run_command("sudo ln -sf /etc/nginx/sites-available/phantom_c2 /etc/nginx/sites-enabled/", "Enabling Nginx site")
            self.run_command("sudo rm -f /etc/nginx/sites-enabled/default", "Removing default Nginx site")
            self.run_command("sudo nginx -t", "Testing Nginx configuration")
            self.run_command("sudo systemctl restart nginx", "Restarting Nginx")
            return True
        except Exception as e:
            print(f"❌ Failed to setup Nginx: {e}")
            return False
    
    def create_startup_scripts(self):
        """Create startup scripts"""
        # Main startup script
        startup_script = """#!/bin/bash
cd "$(dirname "$0")"
source phantom_env/bin/activate

# Start C2 server
python3 phantom_c2_server.py &
C2_PID=$!

# Start DuckDNS updater
python3 duckdns_updater.py &
DNS_PID=$!

# Wait for processes
wait $C2_PID $DNS_PID
"""
        
        try:
            with open("start_phantom_c2.sh", 'w') as f:
                f.write(startup_script)
            
            self.run_command("chmod +x start_phantom_c2.sh", "Making startup script executable")
            return True
        except Exception as e:
            print(f"❌ Failed to create startup script: {e}")
            return False
    
    def setup_logging(self):
        """Set up logging configuration"""
        logrotate_config = """
/var/log/phantom_c2/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 644 root root
    postrotate
        systemctl reload phantom_c2
    endscript
}
"""
        
        try:
            self.run_command("sudo mkdir -p /var/log/phantom_c2", "Creating log directory")
            self.run_command("sudo chown root:root /var/log/phantom_c2", "Setting log directory permissions")
            
            with open("phantom_c2_logrotate", 'w') as f:
                f.write(logrotate_config)
            
            self.run_command("sudo cp phantom_c2_logrotate /etc/logrotate.d/phantom_c2", "Setting up log rotation")
            return True
        except Exception as e:
            print(f"❌ Failed to setup logging: {e}")
            return False
    
    def create_config_files(self):
        """Create configuration files"""
        # Create DuckDNS token file template
        duckdns_template = """# DuckDNS Token
# Replace this with your actual DuckDNS token
# Get your token from: https://www.duckdns.org/
DUCKDNS_TOKEN=your_duckdns_token_here
"""
        
        try:
            with open("duckdns_token.txt.template", 'w') as f:
                f.write(duckdns_template)
            
            print("📝 Created configuration templates:")
            print("   - duckdns_token.txt.template")
            print("   Please update these files with your actual values")
            return True
        except Exception as e:
            print(f"❌ Failed to create config files: {e}")
            return False
    
    def deploy(self):
        """Main deployment function"""
        print("🚀 Starting PhantomNet C2 deployment on Ubuntu 24.04 VPS")
        print("=" * 60)
        
        steps = [
            ("Updating system", self.update_system),
            ("Installing dependencies", self.install_dependencies),
            ("Setting up Python environment", self.setup_python_environment),
            ("Generating SSL certificates", self.generate_ssl_certificates),
            ("Setting up firewall", self.setup_firewall),
            ("Configuring fail2ban", self.setup_fail2ban),
            ("Setting up Nginx proxy", self.setup_nginx_proxy),
            ("Creating startup scripts", self.create_startup_scripts),
            ("Setting up logging", self.setup_logging),
            ("Creating config files", self.create_config_files)
        ]
        
        for step_name, step_func in steps:
            print(f"\n📋 {step_name}...")
            if not step_func():
                print(f"❌ Deployment failed at: {step_name}")
                return False
        
        # Create systemd services
        print("\n📋 Creating systemd services...")
        self.create_systemd_service("phantom_c2", f"{os.getcwd()}/start_phantom_c2.sh", "PhantomNet C2 Server")
        
        print("\n✅ Deployment completed successfully!")
        print("\n📋 Next steps:")
        print("1. Update duckdns_token.txt with your DuckDNS token")
        print("2. Update SERVER_URL in phantom_client.py with your domain")
        print("3. Start the service: sudo systemctl start phantom_c2")
        print("4. Check status: sudo systemctl status phantom_c2")
        print("5. View logs: sudo journalctl -u phantom_c2 -f")
        print("\n🌐 Admin panel will be available at: http://your-server-ip")
        print("🔐 Default admin credentials: admin / phantom_admin_2024")
        
        return True

def main():
    """Main entry point"""
    if os.geteuid() != 0:
        print("❌ This script must be run as root (use sudo)")
        sys.exit(1)
    
    deployer = UbuntuVPSDeployer()
    if deployer.deploy():
        print("\n🎉 PhantomNet C2 is ready for deployment!")
    else:
        print("\n💥 Deployment failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
