#!/bin/bash 

sudo docker build . --tag game_shark
sudo docker run -d -p 2222:22 -p 10001:10001 --cap-add=SYS_PTRACE --cap-add=CAP_LINUX_IMMUTABLE -it game_shark

# DEBUG version -- goes into the container automatically
docker_ps=$(sudo docker ps -q | head -n1) 
sudo docker exec -u root -it $docker_ps /bin/bash

#sudo docker kill $docker_ps
