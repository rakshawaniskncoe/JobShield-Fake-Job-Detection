import re

patterns = {
    'Upfront payment requested': r'registration fee|security deposit|upfront payment|training fee',
    'Unrealistic earnings promise': r'earn money daily|guaranteed income|get rich quick',
    'Urgent hiring pressure': r'apply immediately|limited slots|urgent hiring',
    'No experience required': r'no experience required|no skills required',
    'Unofficial communication channel': r'whatsapp|telegram'
}
def detect_risks(text, company_profile, has_company_logo):
    risks = [label for label, pattern in patterns.items()
             if re.search(pattern, text, re.IGNORECASE)]

    if not company_profile.strip():
        risks.append('Missing company profile')

    if not has_company_logo:
        risks.append('Company logo absent')

    return risks
