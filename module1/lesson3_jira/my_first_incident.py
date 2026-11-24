from incident import report_incident

result = report_incident(
    agent='health.py',
    severity='CRITICAL',
    message='Synthetic test: application process is unavailable',
    incident_id='EC2-PROCESS-DOWN-001',
    evidence='Health check returned unhealthy',
    recommendation='Inspect process status and service logs'
)
print(result)
