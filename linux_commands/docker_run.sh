#!/bin/bash 

sudo docker build . --tag linux101
sudo docker run -d -p 2228:22 --cap-add=SYS_PTRACE -it linux101

# DEBUG version -- goes into the container automatically
docker_ps=$(sudo docker ps -q | head -n1) 
sudo docker exec -u root -it $docker_ps /bin/bash
sudo docker kill $docker_ps