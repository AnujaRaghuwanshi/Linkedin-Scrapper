LinkedInDumper

LinkedInDumper is a Python 3 script that collects employee information from a LinkedIn company page.

What it does

The script retrieves basic employee details such as:

First name
Last name
Job title
Location
Profile link

It can also generate email addresses automatically based on names if you provide an email format.

Requirements

To use this script, you need:

A LinkedIn account
Your LinkedIn session cookie (li_at)
A LinkedIn company URL
How to get your LinkedIn cookie
Log in to LinkedIn in your browser
Open Developer Tools (Inspect → Application/Storage → Cookies)
Find the cookie named li_at
Copy its value
How to get company URL

Search for the company on LinkedIn.
Example format:

https://www.linkedin.com/company/apple
Usage

Run the script like this:

python3 linkedindumper.py --url <company-url> --cookie <cookie>

Optional parameters:

--quiet → show only results
--include-private-profiles → include hidden profiles
--jitter → add delay to avoid rate limits
--email-format → generate emails
Email format examples
{0}.{1}@example.com     → john.doe@example.com  
{0[0]}.{1}@example.com  → j.doe@example.com  
{1}@example.com         → doe@example.com  
{0}@example.com         → john@example.com  
{0[0]}{1[0]}@example.com → jd@example.com  
Output

The output is shown like a CSV file:

Firstname;Lastname;Email;Position;Location;Profile
John;Doe;john.doe@example.com;Engineer;Berlin;https://linkedin.com/...
Limitations
LinkedIn only allows up to 1000 results
Some profiles are private (missing name/profile link)
Results depend on your LinkedIn account connections
Too many requests may trigger rate limits
Notes
This script uses an unofficial LinkedIn API
Use --jitter if you get blocked or rate limited