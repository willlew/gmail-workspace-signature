# Gmail Signatures Automation

🚀 **Automate Gmail signature management for your entire Google Workspace organization**

This Python script automatically sets and updates Gmail signatures for users in your Google Workspace, ensuring consistent branding and formatting across your organization.

## ✨ Features

- 📧 **Bulk signature updates** for all users in your Google Workspace
- 🎨 **Template-based signatures** with customizable HTML templates
- 📊 **Google Sheets integration** for easy user data management
- 🔄 **Automated synchronization** of user information (name, title, phone, location)
- 🏢 **Multi-location support** with different templates per city/office

## 📋 Prerequisites

Before running this script, ensure you have:

- [ ] **Google Workspace Admin** access
- [ ] **Google Cloud Platform (GCP) project** with the following APIs enabled:
  - Gmail API
  - Google Sheets API
  - Admin SDK Directory API
- [ ] **Service Account** with domain-wide delegation
- [ ] **Service account credentials file** (JSON format)

### Required API Scopes

The service account needs the following OAuth 2.0 scopes:

```
https://www.googleapis.com/auth/gmail.settings.basic
https://www.googleapis.com/auth/gmail.settings.sharing
https://www.googleapis.com/auth/admin.directory.user.readonly
https://www.googleapis.com/auth/spreadsheets.readonly
```

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/viascience-security/gmail-signatures.git
cd gmail-signatures
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Google Cloud Service Account

1. Create a GCP project or use an existing one
2. Enable the required APIs (Gmail, Sheets, Admin SDK)
3. Create a service account with domain-wide delegation
4. Download the service account JSON file
5. Place the file in the project directory as `service-account-file.json`

### 4. Configure Google Sheets

Create a Google Sheet with the following columns:
- `email` - User's email address
- `firstname` - User's first name
- `lastname` - User's last name
- `title` - Job title
- `phone` - Phone number
- `template` - Template name (e.g., "template1", "template2")

### 5. Update Configuration

Edit `signatures.py` and replace:
- `'Your-Spreadsheet-ID'` with your actual Google Sheets ID
- Verify the service account file path

### 6. Run the Script

```bash
python signatures.py
```

## 📁 Project Structure

```
gmail-signatures/
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── signatures.py          # Main script
├── template1.html         # Signature template for location 1
├── template2.html         # Signature template for location 2
├── template3.html         # Signature template for location 3
└── service-account-file.json  # Your GCP service account credentials (not included)
```

## 🎨 Template Customization

The HTML templates use Jinja2 templating. Available variables:

- `{{ firstname }}` - User's first name
- `{{ lastname }}` - User's last name
- `{{ title }}` - Job title
- `{{ phone }}` - Phone number

Example template structure:
```html
<div>
  <strong>{{ firstname }} {{ lastname }}</strong><br>
  {{ title }}<br>
  📞 {{ phone }}
</div>
```

## ⚠️ Security Considerations

- **Never commit** your `service-account-file.json` to version control
- Add `service-account-file.json` to your `.gitignore`
- Use environment variables for sensitive configuration in production
- Regularly rotate service account keys
- Monitor API usage and access logs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### v1.0.0
- Initial release
- Basic signature automation functionality
- Multi-template support
- Google Sheets integration 