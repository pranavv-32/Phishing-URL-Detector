url = input("Enter a URL to scan: ") 
risk_score = 0

if not url.startswith("https://"):
	risk_score += 2
	print("Warning: Insecure HTTP connection")

if "@" in url:
	risk_score += 3
	print("Contains '@' symbol which can redirect users")
	
if len(url) > 75:
	risk_score += 1
	print("Unusually long URL (over 75 characters)")
	
keywords = ["login", "kyc", "bank", "verify", "update", "free"]

for word in keywords:
	if word in url.lower():
		risk_score += 2
		print("Suspicious keyword found:", word)
		
		
print("Total Risk Score:", risk_score)

if risk_score >= 4:
	print ("HIGH RISK: Likely Phishing Link!")
elif risk_score >= 2:
	print ("MEDIUM RISK: Be Careful!")
else:
	print ("LOW RISK: Link appears safe.")																										
