

#  Estructura de clases

Logger:
+ Handler
+ Formatter
+ Filter

Handler:
+ Formatter
+ Filter

Formatter: Definido por un string o por una funcion
Filter: Definido una clase heredando (logging.Filter)

#   Estructura de paquetes


#   Clase Logger

Creaciones
```python
#   Uso recomendado, da el paquete correspondiente
logger = logging.Logger(__name__) 

#   Logger root
logger = logging.Logger()

#   Logger con nombre definido
logger = logging.Logger("AlgunString.NoConvencional")

```

Fijar un log define el límite en la jerarquía que será mandado a los
handlers o propagados. Se define en el logger:
```python
logger.setLevel(logging.CRITICAL)
logger.setLevel(logging.ERROR)
logger.setLevel(logging.WARNING)    # Default
logger.setLevel(logging.INFO)    
logger.setLevel(logging.DEBUG)    

#   Especial que hereda el nivel parent
logger.setLevel(logging.NOTSET)    
```

En el proceso de llamar al logger, se utilizan las funciones que 
hacen referencia a algún nivel descrito anteriormente.
```python
logger.critical(msg)
logger.error(msg)
logger.warning(msg)
logger.info(msg)
logger.debug(msg)

#   Caso especial de excpetion:
# Tiene el mismo nivel que error añadiendo "Stack Trace"
logger.exception(msg) 
#   i. e., es equivalente a:
logger.error(msg, exc_info=True)
```
Todas las funciones pueden tener este comportamiento de mannejo de error
porque estan definidas a con la plantilla de la funcion debug
para más información:
<https://docs.python.org/3/library/logging.html#logging.Logger.debug>



#   Clase Handler:

Contiene la información del manejador de archivos donde es dirigida
la salida.

```python

#   Se pueden defininor archivos 
fileH = logging.FileHandler(file_name)

#   Se pueden definir manejadores que con comportamiento  Stream
stream = logging.StreamHandler(sys.sdout) 

#   Handler que direcciona a nada, permite solo propagar
null = logging.NullHandler()

#   Hay más que pueden ustilizar otro tipo de medios como Sockets
```

NullHandler para el desarrollo de librerías:
```
NullHandler

Added in version 3.1.

The NullHandler class, located in the core logging package, does not do any formatting or output. It is essentially a ‘no-op’ handler for use by library developers.

class logging.NullHandler

    Returns a new instance of the NullHandler class.

    emit(record)

        This method does nothing.

    handle(record)

        This method does nothing.

    createLock()

        This method returns None for the lock, since there is no underlying I/O to which access needs to be serialized.

See Configuring Logging for a Library for more information on how to use NullHandler.
```


#   Clase Filter:

Un filtro esse programa a partir de una clase base `logging.Filter()`
Dentro se definene funciones que regresan valoraciones de verdadero o falso que implican la salida o seguimiento de la información o cierta información.

```python

#   Se pueden defininir filtros a la medida
filt =  logging.Filter()

#   TODO: filtro 
```

#   Configuraciones compartidas 


En los paquetes y módulos que solo se busca realizar la propagación

```python
#   Logger
import logging
logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())
logger.setLevel(logging.NOTSET)
if logger.hasHandlers():
    logger.handlers.clear()
```

En el main se busca aceptar los log que fueron propagados y reportar los 
logs dentro de la ejecución de la implementación.
Por lo tanto hay 2 logger, un root que acepta todo y uno local.
Si bien se puede configurar el local igual que el de los moódulos, se optó por hacer 2 y dirigirlo al mismo handler para tener niveles de configuración distintos

```python
#   Logger
import logging
logger = logging.getLogger(__name__)
if logger.hasHandlers():
    logger.handlers.clear()
logger.addHandler(logging.NullHandler())
logger.setLevel(logging.NOTSET)

def fresh_log(filename, level ):
    
    #   Handler
    file_handler = logging.FileHandler(filename, mode="a")
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    
    ## Set root logging
    logger_root = logging.getLogger()
    if logger_root.hasHandlers():
        logger_root.handlers.clear()
    logger_root.addHandler(file_handler)
    logger_root.setLevel(logging.WARNING)
    
    # MAIN logger
    if logger.hasHandlers():
        logger.handlers.clear()
    logger.addHandler(file_handler)
    logger.setLevel(level)
    logger.propagate = False
```

En extensión, en el main tiene que existir una parte donde se llama `fresh_log`
```python
if __name __"__main__":
    #   argparse code
    
    #   Logger
    if arg.warnings:
        level = logging.WARNING
    if arg.verbose:
        level = logging.INFO
    if arg.debug:
        level = logging.DEBUG
    
    log_name = os.path.join(arg.directory, "somename.log")
    fresh_log(log_name, level)
    
    #   main
```


#   Configuración por diccionarios
