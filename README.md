# RBCAPP1 Monitoring Assignment

## Setup Instructions

1. Install Python 3.10+ and requirements
```bash
pip install -r requirements.txt
```

2. Run service_check.py to generate some data
```bash
python monitor/service_check.py
```

3. Start Flask app
```bash
python api/app.py
```

4. Run Ansible playbook with actions:
```bash
ansible-playbook -i ansible/inventory.ini ansible/assignment.yml -e "action=verify_install"
ansible-playbook -i ansible/inventory.ini ansible/assignment.yml -e "action=check-disk"
ansible-playbook -i ansible/inventory.ini ansible/assignment.yml -e "action=check-status"
```

5. Test API endpoints
```bash
curl -X POST http://localhost:5000/add -H "Content-Type: application/json" -d '{"service_name":"httpd","service_status":"UP","host_name":"host1"}'
curl http://localhost:5000/healthcheck
curl http://localhost:5000/healthcheck/httpd
```

6. Test CSV filtering (Test3)
```bash
python filter_sales.py
```