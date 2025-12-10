
#lo primero a hacer es instalar polybar

sudo apt update

sleep 1

sudo apt install polybar

echo "! Listo !"
#Para lo que es que funcione de manera correcta
#debes de moverlo a la carpeta config y que funcione
#por lo que debes configurarlo primero
#en modo ordenado lo primero sera crear la carpeta de esta y su ubicacion

 mkdir -p ~/.config/polybar/scripts

#copia la configuracion despues de intalar polybar

 cp /etc/polybar/config.ini ~/.config/polybar/config.ini




