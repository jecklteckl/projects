jeroen@localhost:~/projects/nextcloud-ffmpeg> docker build -t nextcloud-ffmpeg:fpm -f Dockerfile .

docker tag nextcloud-ffmpeg:fpm ghcr.io/jecklteckl/nextcloud-ffmpeg:fpm

docker push ghcr.io/jecklteckl/nextcloud-ffmpeg:fpm
