from engine.redactor import redact_personal_info
from engine.triage_response_generator import build_structured_summary, build_plan
from engine.rules_engine import RulesConfig

rules = RulesConfig.load_from_file('config/rules.yaml')

def generate_prab_response(referral):
    redacted = redact_personal_info(referral)
    summary = build_structured_summary(redacted, rules)
    plan = build_plan(redacted, rules)
    return f"{summary}\n\n{plan}"

if __name__ == '__main__':
    print(generate_prab_response('Sample referral text'))
