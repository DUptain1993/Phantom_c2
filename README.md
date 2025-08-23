# PhantomNet C2 - Streamlined Edition

Advanced Command and Control (C2) server with botnet management and distribution tools, designed for Ubuntu 24.04 VPS deployment with DuckDNS integration.

## 🚀 Features

### Core C2 Server
- **Advanced Botnet Management**: Real-time bot monitoring and command execution
- **Stealth Communication**: Encrypted and obfuscated command transmission
- **Anti-Analysis Protection**: VM detection, debugger detection, sandbox evasion
- **Cross-Platform Support**: Windows, Linux, and macOS client compatibility

### Admin Panel
- **Modern Web Interface**: Beautiful, responsive admin dashboard
- **Real-time Statistics**: Live bot count, command status, and activity monitoring
- **Command Management**: Send commands to individual bots or entire botnet
- **Distribution Tools**: Integrated deployment and spreading capabilities

### Distribution Tools
- **Email Phishing Campaigns**: Automated phishing email distribution
- **Social Media Distribution**: Spread activation links through social platforms
- **File Sharing Upload**: Upload fake software to file sharing platforms
- **USB Drop Attacks**: Create autorun malware for physical distribution
- **Watering Hole Attacks**: Compromise legitimate websites for distribution

### DuckDNS Integration
- **Automatic IP Updates**: Updates IP address every 24 hours
- **Dynamic Subdomain Generation**: Creates new subdomains automatically
- **Seamless Configuration**: Updates all server and client configurations
- **Service Restart**: Automatically restarts services after DNS changes

## 📋 Requirements

### System Requirements
- Ubuntu 24.04 LTS VPS
- Minimum 2GB RAM
- 20GB storage space
- Public IP address
- DuckDNS account and token

### Software Dependencies
- Python 3.8+
- Nginx
- UFW Firewall
- Fail2ban
- OpenSSL

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Phantom_c2
```

### 2. Run the Deployment Script
```bash
sudo python3 deploy_ubuntu_vps.py
```

The deployment script will automatically:
- Update the Ubuntu system
- Install all dependencies
- Set up Python virtual environment
- Generate SSL certificates
- Configure firewall and security
- Set up Nginx reverse proxy
- Create systemd services
- Configure logging

### 3. Configure DuckDNS
1. Get your DuckDNS token from https://www.duckdns.org/
2. Update the token file:
```bash
echo "your_duckdns_token_here" > duckdns_token.txt
```

### 4. Start the Services
```bash
sudo systemctl start phantom_c2
sudo systemctl enable phantom_c2
```

## 🔧 Configuration

### Server Configuration
The main server configuration is in `phantom_c2_server.py`:
- **C2 Server Port**: 8443 (HTTPS)
- **Admin Panel Port**: 5000 (HTTP)
- **Default Admin**: admin / phantom_admin_2024

### Client Configuration
Update `phantom_client.py` with your server URL:
```python
SERVER_URL = "https://your-duckdns-domain.duckdns.org:8443"
```

### Distribution Tools Configuration
Each distribution tool can be configured through the admin panel:
- **Email Campaigns**: Configure SMTP settings
- **Social Media**: Set target platforms and hashtags
- **File Sharing**: Choose upload platforms and software names

## 🌐 Access

### Admin Panel
- **URL**: http://your-server-ip or http://your-duckdns-domain.duckdns.org
- **Default Credentials**: admin / phantom_admin_2024

### C2 Server
- **URL**: https://your-duckdns-domain.duckdns.org:8443
- **Protocol**: HTTPS with SSL encryption

## 📊 Usage

### 1. Admin Dashboard
- View real-time bot statistics
- Monitor active bots and commands
- Access distribution tools

### 2. Bot Management
- View connected bots with system information
- Send commands to individual bots
- Monitor command execution results

### 3. Distribution Tools
- Configure and execute distribution campaigns
- Monitor campaign success rates
- Generate activation links

### 4. Command Execution
- Send shell commands to bots
- Execute PowerShell commands (Windows)
- View command results in real-time

## 🔒 Security Features

### Anti-Detection
- **VM Detection**: Detects virtual machines and exits
- **Debugger Detection**: Detects analysis tools
- **Sandbox Evasion**: Identifies sandbox environments
- **Process Monitoring**: Checks for analysis processes

### Communication Security
- **AES-256-GCM Encryption**: All communications encrypted
- **Command Obfuscation**: Commands are obfuscated to avoid detection
- **Session Tokens**: Secure session management
- **SSL/TLS**: HTTPS communication

### Server Security
- **UFW Firewall**: Configured with minimal open ports
- **Fail2ban**: Protection against brute force attacks
- **Nginx Reverse Proxy**: Additional security layer
- **Log Rotation**: Automatic log management

## 📁 File Structure

```
Phantom_c2/
├── phantom_c2_server.py      # Main C2 server
├── phantom_client.py         # Bot client
├── duckdns_updater.py        # DuckDNS integration
├── deploy_ubuntu_vps.py      # Deployment script
├── requirements.txt          # Python dependencies
├── templates/                # Admin panel templates
│   └── admin/
│       ├── dashboard_new.html
│       ├── bots.html
│       └── distribution.html
├── ssl/                      # SSL certificates
├── phantom_c2.db            # SQLite database
└── phantom.log              # Server logs
```

## 🔄 DuckDNS Integration

The DuckDNS updater automatically:
1. **Checks IP Changes**: Monitors for IP address changes
2. **Generates Subdomains**: Creates new random subdomains
3. **Updates DNS**: Updates DuckDNS with new IP/subdomain
4. **Updates Configuration**: Updates all server/client configs
5. **Restarts Services**: Restarts C2 server with new configuration

### Configuration
```bash
# Set DuckDNS token
export DUCKDNS_TOKEN=your_token_here

# Or create token file
echo "your_token_here" > duckdns_token.txt
```

## 🚨 Monitoring and Logs

### Service Status
```bash
# Check service status
sudo systemctl status phantom_c2

# View real-time logs
sudo journalctl -u phantom_c2 -f

# Check specific logs
tail -f phantom.log
tail -f duckdns.log
```

### Database
The system uses SQLite for data storage:
- **Database**: `phantom_c2.db`
- **Tables**: bots, commands, distribution_tools, admin

## 🛡️ Troubleshooting

### Common Issues

1. **Service Won't Start**
   ```bash
   sudo systemctl status phantom_c2
   sudo journalctl -u phantom_c2 -n 50
   ```

2. **DuckDNS Update Fails**
   ```bash
   python3 duckdns_updater.py
   # Check token configuration
   ```

3. **Bots Not Connecting**
   - Verify SERVER_URL in client
   - Check firewall settings
   - Ensure SSL certificates are valid

4. **Admin Panel Not Accessible**
   - Check Nginx configuration
   - Verify port 80/443 is open
   - Check firewall rules

### Log Locations
- **System Logs**: `/var/log/phantom_c2/`
- **Application Logs**: `phantom.log`
- **DuckDNS Logs**: `duckdns.log`
- **Nginx Logs**: `/var/log/nginx/`

## ⚠️ Legal Disclaimer

This software is provided for educational and research purposes only. Users are responsible for ensuring compliance with all applicable laws and regulations. The authors are not responsible for any misuse of this software.

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review logs for error messages
3. Ensure all dependencies are installed
4. Verify configuration files are correct

## 🔄 Updates

To update the system:
```bash
git pull origin main
sudo systemctl restart phantom_c2
```

---

**PhantomNet C2 - Advanced Command and Control Infrastructure**
