#!/bin/bash 

sudo docker build . --tag parser_diff

if [ $? -ne 0 ]; then
  exit 1
fi 
sudo docker run -d -p 2222:22 -it parser_diff
if [ $? -ne 0 ]; then
  exit 1
fi 

# DEBUG version -- goes into the container automatically
docker_ps=$(sudo docker ps -q | head -n1) 
sudo docker exec -u root -it $docker_ps /bin/bash


if [ $DEBUG = "true" ]; then
	sudo docker kill $docker_ps
fi
