# PhantomNet - Advanced C2 Botnet Platform

A sophisticated Command & Control (C2) botnet platform with advanced evasion techniques, automated target discovery, and comprehensive system monitoring capabilities.

## 🚀 Features

### Core C2 Capabilities
- **Advanced Evasion Techniques**: Anti-debugging, VM detection, sandbox evasion
- **Automated Target Discovery**: Shodan integration, network scanning, DNS enumeration
- **Payload Generation**: Multi-platform payload creation (Windows, Linux, macOS)
- **Campaign Management**: Automated exploitation campaigns with success tracking
- **Task Execution**: Remote command execution, file operations, process injection
- **Threat Intelligence**: Integration with multiple threat intelligence feeds

### Advanced Features
- **System Monitoring**: Hardware specs, OS details, performance metrics
- **Network Intelligence**: Local network discovery, port scanning, vulnerability assessment
- **Process Control**: Real-time process tracking, injection capabilities
- **File System Operations**: Browse, download, upload, and manipulate files
- **Registry Access**: Windows registry analysis and modification
- **Surveillance Tools**: Screenshots, webcam capture, microphone recording, keylogging
- **DuckDNS Integration**: Automatic IP updates for dynamic DNS

## 📋 Requirements

### Server Requirements
- Ubuntu 24.04 LTS (recommended)
- Python 3.8+
- 2GB RAM minimum
- 10GB storage space
- Root access

### Client Requirements
- Python 3.6+
- Windows/Linux/macOS support
- Network connectivity to server

## 🛠️ Installation

### Quick Deployment (Ubuntu VPS)

1. **Clone the repository**:
```bash
git clone <repository-url>
cd Phantom_c2
```

2. **Run the deployment script**:
```bash
sudo python3 deploy_ubuntu_vps.py
```

3. **Follow the prompts**:
   - Enter your server IP address
   - Set admin password (or use default)
   - Wait for automatic deployment

4. **Access the admin panel**:
   - URL: `http://your-server-ip:80`
   - Username: `admin`
   - Password: `phantom_admin_2024` (or your custom password)

### Manual Installation

1. **Install system dependencies**:
```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv nginx ufw
```

2. **Setup Python environment**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. **Configure firewall**:
```bash
sudo ufw allow ssh
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 8443/tcp
sudo ufw enable
```

4. **Start the server**:
```bash
python3 phantom_c2_server.py
```

## 🔧 Configuration

### Server Configuration

Edit `phantom_c2_server.py` to modify server settings:

```python
# Server configuration
HOST = '0.0.0.0'  # Listen on all interfaces
PORT = 8443       # Server port
```

### Client Configuration

Edit `phantom_client.py` to set server connection:

```python
# Update these values
SERVER_URL = "http://your-server-ip:80"  # Your server URL
```

## 📱 Client Deployment

### Windows Deployment

1. **Install Python dependencies**:
```bash
pip install pycryptodome psutil requests
```

2. **Configure client**:
```bash
# Edit phantom_client.py and update SERVER_URL
```

3. **Run client**:
```bash
python phantom_client.py
```

### Linux/macOS Deployment

1. **Install dependencies**:
```bash
pip3 install pycryptodome psutil requests
```

2. **Configure and run**:
```bash
python3 phantom_client.py
```

## 🌐 DuckDNS Integration

### Setup DuckDNS

1. **Create DuckDNS account**:
   - Go to [duckdns.org](https://www.duckdns.org)
   - Create account and subdomain

2. **Configure in admin panel**:
   - Login to admin panel
   - Go to "DuckDNS Configuration"
   - Enter your domain and token
   - Enable automatic updates

3. **Update client configuration**:
   - Use your DuckDNS domain instead of IP
   - Example: `https://your-domain.duckdns.org`

## 🔒 Security Considerations

### Server Security
- Change default admin password immediately
- Use strong, unique passwords
- Enable SSL/TLS encryption
- Configure firewall properly
- Monitor access logs regularly

### Client Security
- Only deploy on authorized systems
- Ensure proper permissions for monitoring features
- Follow local privacy laws and regulations
- Obtain necessary consent for monitoring

## 📊 Admin Panel Features

### Dashboard
- System overview and statistics
- Connected systems count
- Recent activity monitoring
- Quick access to all features

### System Management
- **Connected Systems**: View all connected clients
- **System Information**: Detailed hardware and OS data
- **Network Scanning**: Network topology analysis
- **Process Monitoring**: Real-time process tracking
- **File System**: Browse and analyze files
- **Registry**: Windows registry analysis

### Advanced Monitoring
- **Screenshots**: Desktop capture management
- **Webcam**: Camera monitoring interface
- **Microphone**: Audio recording management
- **Keylogger**: Keystroke analysis tools

## 🛠️ Management Commands

### Service Management
```bash
# Start service
sudo systemctl start phantomnet

# Stop service
sudo systemctl stop phantomnet

# Restart service
sudo systemctl restart phantomnet

# Check status
sudo systemctl status phantomnet

# View logs
sudo journalctl -u phantomnet -f
```

### Nginx Management
```bash
# Test configuration
sudo nginx -t

# Reload configuration
sudo systemctl reload nginx

# Restart Nginx
sudo systemctl restart nginx
```

### Firewall Management
```bash
# Check firewall status
sudo ufw status

# Allow additional ports
sudo ufw allow <port>/tcp

# Block IP addresses
sudo ufw deny from <ip-address>
```

## 🔧 Troubleshooting

### Common Issues

1. **Client can't connect to server**:
   - Check firewall settings
   - Verify server IP/domain
   - Ensure server is running
   - Check network connectivity

2. **Admin panel not accessible**:
   - Verify Nginx is running
   - Check port 80 is open
   - Review Nginx error logs
   - Confirm service is active

3. **DuckDNS not updating**:
   - Verify domain and token
   - Check internet connectivity
   - Review server logs
   - Ensure automatic updates are enabled

### Log Analysis

View detailed logs for troubleshooting:

```bash
# Server logs
sudo journalctl -u phantomnet -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# Application logs
tail -f phantom.log
```

## 📝 License

This project is for legitimate system administration and monitoring purposes only. Users are responsible for complying with all applicable laws and regulations.

## ⚠️ Disclaimer

This software is intended for authorized system administration and monitoring only. Users must:
- Obtain proper authorization before deployment
- Comply with all applicable privacy laws
- Respect user privacy and consent requirements
- Use only for legitimate administrative purposes

## 🤝 Support

For support and questions:
- Review the documentation
- Check troubleshooting section
- Ensure proper configuration
- Verify system requirements

---

**Note**: This is a legitimate system monitoring tool. Use responsibly and in compliance with all applicable laws and regulations.
