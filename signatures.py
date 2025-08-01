from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from jinja2 import Template
import gspread

# Define the scope for both Gmail and Sheets API
SCOPES = [
    'https://www.googleapis.com/auth/gmail.settings.basic',
    'https://www.googleapis.com/auth/gmail.settings.sharing',
    'https://www.googleapis.com/auth/admin.directory.user.readonly',
    'https://www.googleapis.com/auth/spreadsheets.readonly'
]

# Load credentials and create a service for the Sheets API
creds = service_account.Credentials.from_service_account_file(
        'service-account-file.json', scopes=SCOPES)
gc = gspread.authorize(creds)

# Open the Google Spreadsheet (Replace 'Your-Spreadsheet-ID' with the actual ID of your spreadhseet)
sheet = gc.open_by_key('Your-Spreadsheet-ID')
# Select worksheet within the Spreadsheet by title (Replace 'Sheet-Name' with your sheet tab name)
worksheet = sheet.sheet1

# Get all records from the sheet
rows = worksheet.get_all_records()

# Iterate through each row in the Google Sheet
for row in rows:
    user_email = row['email']
    #this needs an admin account with domain-wide delegation like a super admin of your Google Workspace
    impersonated_creds = creds.with_subject(user_email)
    GMAIL = build('gmail', 'v1', credentials=impersonated_creds, cache_discovery=False)

    # Get the primary email address
    addresses = GMAIL.users().settings().sendAs().list(userId='me', fields='sendAs(isPrimary,sendAsEmail)').execute().get('sendAs')
    primary_address = next((addr for addr in addresses if addr.get('isPrimary')), None)

    # Read and render the template
    template_file = row['template'] + '.html'
    with open(template_file, 'r', encoding='utf-8') as file:
        template = Template(file.read())
    rendered = template.render(firstname=row['firstname'], lastname=row['lastname'], title=row['title'], phone=row['phone'])

    signature = {'signature': rendered}

    try:
        rsp = GMAIL.users().settings().sendAs().patch(userId='me', sendAsEmail=primary_address['sendAsEmail'], body=signature).execute()
    except HttpError as error:
        print(f'Signature for {user_email} did not update. {error}')
        continue

print("Script completed.")
