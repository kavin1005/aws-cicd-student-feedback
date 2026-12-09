#!/bin/bash

cd /home/ec2-user/student-feedback-app

nohup python3 app.py > app.log 2>&1 &

echo "Student Feedback application started"
