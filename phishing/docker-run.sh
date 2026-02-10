#!/bin/bash 

sudo docker build . --tag chatgpt-chal

mkdir -p logs
touch logs/record.log
sudo docker run -d -p 8083:8000 -v $(pwd)/logs:/logs -it chatgpt-chal

docker_ps=$(sudo docker ps -q | head -n1) 
sudo docker exec -u root -it $docker_ps /bin/bash
sudo docker kill $docker_ps