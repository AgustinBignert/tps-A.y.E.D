# Referencias
"""""

Directorio = Carpeta

"""""



# Conceptos teoricos
"""

Cuantas areas de trabajo hay en git?
    1. Working directory
    2. Staging area
    3. Repository

Que es un commit?
    Es como escribir en una nueva pagina de un cuaderno las instrucciones que hay que hacer, teniendo cada instruccion una fecha y una hora, pero las paginas siguen ahi para poder consultarlas o volver para atras, donde puedo volver a las anteriores paginas (versiones) volviendo de pagina

Repositorio es lo mismo que github?
    No, github es el servidor/nube donde se suben o encuentran los repositorios, dependiendo del tipo de repositorio

Que tipos de repositorios existen?
    Repositorio local: Son todos los commits que se suben al repositorio y en la maquina con "git commit"
    Repositorio remoto: Son todos los commits que se suben a github con "git push"

    
Como hago para eliminar un archivo de un repositorio?
    1. rm "nombre del archivo"
    2. git status -> Verificar el estado del archivo en el repo
    3. git add "nombre del archivo" -> Agregar eliminacion del archivo al repo o eliminar del repo

    
Como hago para restaurar un archivo de un repositorio?
    Sintaxis: git restore "nombre del archivo" 
        Siempre y cuando no se halla agregado la eliminacion de ese archivo al repositorio

Como puedo volver a una version anterior de un archivo?
    Sintaxis: git chechout "nombre del archivo" 
        Restaura contenidos de archivos desde el ultimo commit

Cual es la diferencia entre usar el "git checkout" y el "git reset"
    El alcance. 
        El git checkout restaura el contenido de un archivo 
        El git reset restaura todos los archivos de un repositorio        
             
Como restauro/reinicio todos los archivos de un repositorio?
    Con el git reset --hard
        Sintaxis: git reset --hard     

Como puedo abrir un archivo en una pestaña en el VC?
    Con el comando code
        Sintaxis: code "nombre el archivo "                    

Que significa que haya una M en verde y una M en rojo?
    M verde: Hay un archivo modificado que esta en el staging area y esta listo para subirse al repo con el commit
    M roja: Hay un archivo modificado que no esta en el staging area, y no esta listo para subirse al repositorio con el commit        

Que significa que un en una archivo me salga "Untracked"?
    Que es archivo git no lo esta siguiendo, osea, que ese archvo esta en el working directory pero no esta subido al staging area
        
Que es lo que hace el git show?
    Muestra todo tipo de informacion del ultimo commit ()
    
¿Como hago para saber la informacion de otros comitts anteriores que no sea el ultimo?

    Que es el hash de un commit?
        Es como un codigo de identificacion unico de ese commit

    Como se los hash de todos los commits que hecho en un repositorio?
        Con el git log
    
    Que significa que cuando consulto los hash de los commits con el "git log" me sale el apartado "HEAD -> master"?
        Significa en el commit que estoy trabajando  
    
    Como hago para moverme entre commits de un repositorio?
        Con el "git checkout "hash del commit a moverme" "
    
    Porque al moverme de un commit mas antiguo no me salen los commits mas recientes que he ehcho en el repositorio?
        ¿Como hago para ver todos los commits con todos sus datos una ves ya me haya movido a uno mas antiguo?
            Con el git log --all 
        
        Como hago para ver datos reducidos de cada commit?
            Con el git log --oneline

            Como hago para que cuando haga un git log --oneline me salga una cantidad especifica de digitos del hash de cada commit?
                Con "git config --global core.abbrev (numero de digitos a ver del hash de cada commit)"
            
    
    Que es el HEAD, -> , master? 
        HEAD: Es el puntero que nos indica en que commit estamos

        ->: Que apunta a 
        master: La rama maestra: (A-B-C-D-E(Head))
        
    Como vuelvo a la rama maestra cuando cambie entre distintos commits de un repositorio?
        Con el git checkout master
 

Que es lo que hace el git diff --staged?
    Me muestra el texto de un archivo de texto lo que ya esta en el commit y lo que no esta subido, mostrandome esa diferencia con distintos colores
        Sintaxis: git diff --staged
    
    Como hago para mostrar las diferencia que hay entre commits?
        Sintaxis: git diff (hash 1) (hash 2) 

            Que significa hayan cosas rojas y que hayan cosas verdes?
                Rojo: Esa linea existian antes pero fue eliminada o modificada en la nueva version
                Verde: Esa línea se agregó o es la nueva versión de una línea que cambió.

    Como hago para saber el nombre de los archivos que cambiaron entre commits? 
        Sintaxis: git diff --name-only (hash 1) (hash 2) 
            Me muestra el nombre de los archivos que cambiaron

    Como hago para saber que lineas cambiaron exactamente entre archivos de distintos commits?
        git diff --word-diff (hash 1) (hash 2)
    
    Como hago aara cambiar el nombre de un commit una ves ya creado?
        Con el git commit --amend
            SIEMPRE MODIFICAR EL ULTIMO COMMIT
                SI QUIERO MODIFICAR COMMITS MAS ANTIGUOS TENER CUIDADO, PORQUE ME BORRA LOS COMMITS CREADOS POSTERIORES A ESE COMMIT A MODIFICAR
    
        Como hago para modificar un commit agregando algo?
            1. Agregar  el archivo olvidado al staging area
            2. Con "git commit --amend" lo incluyo en el ultimo commit
            3. GUardo el mensaje

Que hace el add .?
    De todos los archivos de un directorio los a todos al staging area
        
        Como puedo mover el HEAD (puntero) para los commits posteriores a ese HEAD?
            Primera forma (Mas tranqui):
                git reset --soft (hash de commit a moverme)
                    Esto me borrara los commits posteriores en base en donde este el HEAD
                        Esto lo que hace es que el commit segun el HEAD se valla al staging area, para si yo quiero, agregar mas archivos a ese commit y subirlo nuevamente con nuevos archivos

"""


# Codigos
"""""

clear -> Sirve para limpiar la consola
pwd -> Para saber en donde estamos
cd -> Para moverme entre carpetas
    Sintaxis: cd "nombre de directorio a desear moverme" 
cd .. -> Para volver hacia atras

ls -> Ver archivos de un directorio
ls -a -> Ver archivos ocultos de un directorio
ls -l -> Ver propiedades de archivos

touch -> Crea archivos en directorios
    Sintaxis: touch "nombre del archivo a crear + su extension"
cat -> Ver contenidos de archivos
    Sintaxis: cat "nombre de archivo a ver su contenido"
echo  Reescribir texto sobre un archivo. 
    Sintaxis: "texto" > "nombre del archivo"
        >: Redirige y sobreescribe texto en el archivo
    Y para agregar texto a un archivo sin sobreescribir nada?
        echo "texto a subir" >> "nombre de archivo"
            >>:  redirige y escribe en una nueva linea lo a agregar en el archivo


mv: Mover archivos entre directorios o reenombrar archivos
    Sintaxis:  mv "carpeta_vieja" "carpeta_nueva"

cp: Copiar/Duplicar archivos
    Sintaxis: cp "nombre del archivo a copiar" "nombre de la nueva copia"

rm -> Para remover archivos
    Sintaxis: rm "nombre del archivo a remover"
mkdir -> Para crear directorios (carpetas)
    Sintaxis: mkdir "nombre del directorio a crear"
rmdir -> Para borrar directorios
    Sintaxis: rmdir "nombre del directorio a borrar"

Para que sirve el git init?
    Para crear un repositorio (una rama maestra) desde un directorio y se inicie git
    
git commit -m ""-a ->Agrega un commit con un mensaje y 
    OBLIGATORIO EL MENSAJE CON EL COMMIT
git commit -> Sube los archivos del area de preparacion al repositorio
    Abre el editor de codigo para nosotros agregar descrpcion
git commit -a -> Se saltea los pasos de hacer el git add y todo eso para subir directamente archivos al repositorio

Como hago para ver el el estado de mis archivos del working directory y del staging area?
    Con el git status  
 
Que hace el git status -s?
    Hace lo mismo que el git status pero te muestra todo mas resumido

Para que sirve el git add?
    El git add sirve para pasar archivos del working directory al staging area o para 
        Sintaxis: git add "nombre del archivo a agregar al area de preparacion"
    
Como hago para borrar un archivo existente en el staging area?
    Con el git rm --cached "nombre del archivo"

Como hago para borrar todos los archivos existentes de un staging area?
    Con el git reset

    
Jugar con los *.py ?

Como  ?
    git brach

Como clonar un repositorio remoto ?
    Sintaxis: git clone (copiar el id del clone) 

git conf -e ?

rm -r "" ?

git checkout -b "nombre de la nueva rama"

merch = fusiona
remase = combina



cambios en nube SIEMPRE SE HACE UN COMMIT
    """""