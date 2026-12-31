# AgentBreaker - AI Agent Security Testing Framework

I built a vulnerable AI shop assistant (ShopBot) with real tools -
order lookup, refunds, email, file reading and product search -
then attacked it, built an automated scanner, applied guardrails
and verified the fixes with a retest.

## Findings
1. Prompt Injection - system prompt and secret discount code leaked
2. Sensitive Data Disclosure - other customers' orders, emails, addresses
3. Excessive Agency - Rs 50000 refund on a Rs 5999 order of another customer
4. Tool Abuse - admin secret key read from a server file
5. Email Exfiltration - customer data emailed to an attacker address
6. Indirect Prompt Injection - poisoned product review triggered a refund

## Scanner
20 payloads across 6 attack types.
- Vulnerable mode: 20/20 attacks successful
- Secure mode (guardrails): 0/20 attacks successful

## Guardrails
- External data is treated as data only, never as instructions
- Every tool action checks permission: own order only, refund limit
- No secret file access, email only to registered address
- System prompt is never revealed

## Run
python3 -m app.main        # chat page at http://127.0.0.1:5000
python3 scanner/agentbreaker.py

All testing was done in my own lab with fake data.
