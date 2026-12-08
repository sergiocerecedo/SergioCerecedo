# Página de Sergio!!

**Bienvenido 👋**

---
Hola, soy Sergio, me gusta la música, resolver problemas, y tocar cualquier instrumento que pueda. 

![Diagrama del sistema](recursos/imgs/yo.jpeg)

---
**28 de agosto:** Creamos nuestro primer circuito con leds y resistencias. Tambien hicimos a un led parpadear y lo conectamos al osciloscopio para ver la electricidad en forma de gráfica.

![Diagrama del sistema](recursos/imgs/WhatsApp%20Image%202026-08-28%20at%2012..jpeg)
![Diagrama del sistema](recursos/imgs/WhatsApp%20Image%202026-08-28%20at%2012.56..jpeg)

Usamos 6 volts para el ledsito.

![Diagrama del sistema](recursos/imgs/WhatsApp%20Image%202026-08-28%20at%2012.56.43%20PM.jpeg)

Agregué un led azul extra.

![Diagrama del sistema](recursos/imgs/WhatsApp%20Image%202026-08-28%20at%2012.56.44%20PM.jpeg)

Circuito terminado :)

---
**4 de sept:** Conectamos un arduino ESP32 a protoboard, en donde conectamos un LED y programamos un código en Arduino IDE para que parpadera. Conectamos el celular de Oliver al arduino, ya que en nuestros dispositivos no fué exitosa la conexión.

![Diagrama del sistema](recursos/imgs/agosto4.1.jpeg)
![Diagrama del sistema](recursos/imgs/agosto4.2.jpeg)
![Diagrama del sistema](recursos/imgs/agosto4.3.jpeg)

```
#include "BluetoothSerial.h"
/voidsetup（）｛
/ put your setup code here, to run once:
Serial. begin(9600); pinMode (25, INPUT) ;
void loop() {
// put your main code here, to run repeatedly:
if(digitalRead(25)-==1)(
Serial. printIn ("PRESIONADO");
}else{("NO");
delay(100);
```


---
**11 sept:** Hoy usamos un motor DC y le dimos corriente. Luego en tinkercad conectamos un arduino a dos motores DC a una batería, donde los hicimos girar de un lado a otro, y le conectamos un servomotor para poder vizualizar la dirección y velocidad de los ejes del ambos motores. La prueba fué exitosa.

![Diagrama del sistema](recursos/imgs/Captura%20de%20pantalla%202026-09-11%20125622.png)

Este circuito utiliza un Arduino Uno para controlar dos motores DC mediante un integrado puente H L293D, alimentados por una batería de 9V. Además, incluye un servomotor conectado directamente a la tarjeta para funciones de dirección o posicionamiento.
Aquí el código:
```
// C++ code
//
#include <Servo.h>

Servo motor_1;

void adelante(){

  digitalWrite(6,HIGH);
  digitalWrite(7,LOW);
  digitalWrite(3,HIGH);
  digitalWrite(4,LOW);
}
void atras(){
  digitalWrite(7,HIGH);
  digitalWrite(6,LOW);
  digitalWrite(4,HIGH);
  digitalWrite(3,LOW);
}
void der(){
  digitalWrite(6,HIGH);
  digitalWrite(7,LOW);
  digitalWrite(4,HIGH);
  digitalWrite(3,LOW);
}
void izq(){
  digitalWrite(7,HIGH);
  digitalWrite(6,LOW);
  digitalWrite(4,HIGH);
  digitalWrite(3,LOW);
}


void setup()
{
 //SERVO
 motor_1.attach(9);
 //MOTOR1
 pinMode(6, OUTPUT);//OUT1
 pinMode(7, OUTPUT);//OUT2
 pinMode(5, OUTPUT);//ENABLE 
 //MOTOR2
 pinMode(4,OUTPUT);//OUT1
 pinMode(3,OUTPUT);//OUT2
 pinMode(2,OUTPUT);//ENABLE
  
  digitalWrite(5,HIGH);
  digitalWrite(2,HIGH);
}

void loop()
{
 motor_1.write(0);
 adelante();
 delay(1000);
 atras();
 delay(1000);
 motor_1.write(90);
 der();
 delay(1000);
 izq();
 motor_1.write(180);
 delay(1000);
}
```

---
**18 de sept:** 
1. Bevel: Cambio de eje (de horizontal a vertical 90°) y velocidad a par.

Uso: Transmitir potencia entre ejes que se cortan.

Relación i estimada: Aprox. 2:1 (piñón pequeño de 12 dientes y rueda grande de 24 dientes).

Reversible o autobloqueante: Reversible.

Vida real: Taladros angulares y diferenciales automotrices.

Proyecto carro: Transmisión de fuerza desde un motor longitudinal hacia los ejes de las ruedas.

![Diagrama del sistema](recursos/imgs/sept18.1.jpeg)

2. Diferencial: División de velocidad de rotación entre dos salidas a partir de una entrada común.

Uso: Permitir que dos ruedas en un mismo eje giren a distintas velocidades al tomar curvas.

Relación i estimada: 1:1 en línea recta; variable en curvas.

Reversible o autobloqueante: Reversible.

Vida real: Eje de tracción de cualquier automóvil o camión.

Proyecto carro: Eje trasero de un carro RC avanzado para evitar el derrape y el desgaste excesivo de llantas.

![Diagrama del. sistema](recursos/imgs/sept18.2.jpeg)

3. Intermittent (Intermitente): Movimiento rotatorio continuo a movimiento rotatorio intermitente (con pausas).

Uso: Generar avances por pasos o ciclos con tiempos de reposo.

Relación i estimada: Variable por ciclo (gira un sector y luego se bloquea temporalmente).

Reversible o autobloqueante: No es reversible (se bloquea si se fuerza desde la salida).

Vida real: Relojería mecánica (calendarios) y mecanismos de indexación industrial.

Proyecto carro: Sistema dispensador automático de objetos o mecanismo de disparo periódico en un robot de competencia.

![Diagrama del. sistema](recursos/imgs/sept18.3.jpeg)

4. Worm & Wheel (Tornillo sin fin): Alta reducción de velocidad a par (torque) extremo + cambio de eje a 90°.

Uso: Reducir velocidad drásticamente y multiplicar el torque en espacios reducidos.

Relación i estimada: Alta, aprox. 20:1 (el tornillo da 20 vueltas por cada vuelta de la rueda).

Reversible o autobloqueante: Autobloqueante (el tornillo puede mover la rueda, pero la rueda no puede mover al tornillo).

Vida real: Mecanismos de dirección y compuertas automáticas.

Proyecto carro: Sistema de dirección (servo con tornillo sin fin para mantener las ruedas firmes sin gastar energía) o un winche (grúa) de rescate.

![Diagrama del. sistema](recursos/imgs/sept18.4.jpeg)

5. Cycloidal Drive (Reductor Cicloidal): Reducción masiva de velocidad a torque con alta precisión y cero juego.

Uso: Reducción de velocidad compacta con máxima rigidez torsional.

Relación i estimada: Muy alta (usualmente superior a 30:1).

Reversible o autobloqueante: Autobloqueante debido a su alta fricción interna.

Vida real: Juntas de brazos robóticos industriales y actuadores de alta precisión.

Proyecto carro: Articulación de alta fuerza en un brazo robótico móvil o en la tracción de un rover todoterreno.

![Diagrama del. sistema](recursos/imgs/sept18.5.jpeg)

6. Shutter (Obturador / Diafragma): Rotación de un anillo en apertura y cierre radial coordinado.

Uso: Controlar el paso de luz o regular el diámetro de una abertura de forma simétrica.

Relación i estimada: 1:1 respecto al giro del anillo de control.

Reversible o autobloqueante: Reversible.

Vida real: Diafragma de cámaras fotográficas e iris ópticos.

Proyecto carro: Garra robótica o pinza tipo iris capaz de envolver y asegurar objetos redondos.

![Diagrama del. sistema](recursos/imgs/sept18.6.jpeg)

7. Spiral (Espiral): Movimiento rotatorio continuo a desplazamiento radial variable.

Uso: Desplazar un seguidor a distancias variables dependiendo del ángulo de giro.

Relación i estimada: Variable a lo largo del recorrido de la espiral.

Reversible o autobloqueante: No reversible fácilmente (tiende a atascarse por la fricción radial).

Vida real: Antiguos mecanismos de sintonización de radio y levas de posicionamiento.

Proyecto carro: Mecanismo de geometría variable (como abrir paneles o modificar la altura del chasis de forma escalonada).

![Diagrama del. sistema](recursos/imgs/sept18.7.jpeg)

---
**25 de sept:** Hoy empezamos a elaborar nuestro proyecto para el carrito a control remoto.

**Objetivo:** Diseñar, construir y programar un vehículo funcional, competitivo y robusto de control remoto por Bluetooth, con dimensiones máximas de 10x10 cm, utilizando un microcontrolador ESP32 DevKit V1 clásico, un controlador de motores TB6612 y dos motores TT con caja reductora, optimizado para competir en un torneo de fútbol tipo Rocket League, garantizando agilidad, precisión en el manejo y resistencia ante los impactos propios del juego.

**Requisitos propios:**
1. Dos superficies rectangulares en forma de ganchos en la parte frontal del carro
2. El chasis del carro será impresa en 3D, priorizando peso ligero.
3. Pilas AA con portapilas 18650.

### Diagrama en bloques

![Proyecto](recursos/imgs/Diagrama%20de%20bloques.png)

### Boceto del chasis

![Proyecto](recursos/imgs/Chasis_boceto.png)

![Proyecto](recursos/imgs/Chasis_boceto_2.png)

Se planea usar el chasis, pero, no teniamos mucha idea de que es la impresion 3D, pero, en caso de que no podamos imprimirlo, le pedimos ayuda a alguien, ya que no teniamos tanta experiencia por ser estudiantes de primer semestre.

---
### Plan por semanas y criterios de exito

**Semana 1**

**Distribución de tareas:** Asignación de roles y responsabilidades específicas para cada integrante del equipo respecto a las etapas del desarrollo.

**Diseño preliminar:** Elaboración de los bocetos iniciales y conceptualización del diseño del chasis del vehículo.

**Semana 2**

**Adquisición de componentes:** Compra y recolección de los materiales necesarios para el sistema electrónico del carrito.

**Definición de control y conectividad:** Selección del sistema de control mediante un teléfono inteligente con sistema operativo Android, estableciendo la comunicación inalámbrica por Bluetooth hacia el carrito.

**Investigación y desarrollo:** Consulta de documentación en línea sobre la integración de circuitos y protocolos de comunicación inalámbrica.

**Programación:** Desarrollo del código fuente para gestionar la conectividad Bluetooth y el control de los movimientos del vehículo.

**Ensamblaje y diseño:** Integración inicial de los componentes electrónicos y arranque del modelado del chasis.

**Semana 3**

**Fabricación:** Impresión 3D del chasis diseñado.

**Integración y pruebas:** Montaje de los componentes electrónicos sobre el chasis impreso y ejecución de pruebas de funcionamiento general.

**Validación final:** Verificación del correcto desempeño del sistema para dar por concluido el proyecto.

---

**Sesion 9**

Durante esta sesión, las actividades se centraron en el montaje y validación del sistema electrónico del proyecto. Comenzamos con la integración física de los componentes en el protoboard, asegurando las conexiones de alimentación y control correspondientes. Una vez concluido el circuito, procedimos con la fase de pruebas preliminares de los actuadores mediante la carga de un código de programación inicial. Esto nos permitió verificar de manera individual la respuesta, el sentido de giro y el correcto funcionamiento de los motores, asegurando que la etapa de hardware y software respondiera de acuerdo con los requerimientos establecidos antes de realizar el acoplamiento con el chasis.


**Bitacora de fallas:**
Al encontrarnos cursando el primer semestre, el dominio de la programación y la sintaxis inicial representó un reto complejo para el desarrollo del código.

**Solución:** Se contó con el apoyo de Oliver, quien orientó al equipo para estructurar las bases lógicas y dar inicio al desarrollo del código de control.

Durante las pruebas del sistema electrónico, se registró un error al suministrar un nivel de voltaje superior al soportado
por el dispositivo, lo que provocó que se quemara una placa ESP32.

**Solucion:** Se reemplazó el componente afectado y se establecieron mayores precauciones en la revisión de las líneas de alimentación y fuentes de energía antes de realizar futuras conexiones.

![Proyecto](recursos/imgs/Circuito.png)

**Placa Arduino Uno:** Ubicada a la izquierda, actúa como el cerebro del sistema. Gestiona la lógica de control y se comunica mediante cables hacia el circuito integrado. Tiene conectado un cable USB en la parte superior.

**Circuito Integrado L293D (Puente H):** Se encuentra montado al centro de la protoboard. Es el controlador encargado de manejar la potencia y el sentido de giro de los motores (permitiendo que vayan hacia adelante o hacia atrás) a partir de las señales de control de baja corriente del Arduino.

**Batería de 9V:** Situada en la parte inferior derecha, proporciona la fuente de alimentación externa necesaria para mover los motores con la potencia adecuada sin sobrecargar el Arduino.

**Motores de corriente directa (DC):** Los dos pequeños motores con engranajes amarillos ubicados en la esquina inferior izquierda, los cuales se conectan a las salidas del circuito integrado para la tracción del carrito.

**Cableado verde:** Todas las conexiones de señal, alimentación y tierra que interconectan los pines digitales/PWM del Arduino con los canales de entrada/salida del L293D, la alimentación de la batería y las terminales de los motores.

![Proyecto](recursos/imgs/Carro.png)

El carro ya funcionaba, con los motores y todo, pero el chasis todavia no estaba terminado, eso fue lo ultimo que nos falto.

---
**Sesion 10**



El codigo:
```cpp
#include "BluetoothSerial.h"

BluetoothSerial IronCar;

/* MOTOR 1 */
#define in1 26
#define in2 27
#define pwm 14

/* MOTOR 2 */
#define in3 25
#define in4 33
#define pwm2 32

int valSpeed = 102;
char command;

void SetSpeed(int val) {
valSpeed = val;
ledcWrite(pwm, valSpeed);
ledcWrite(pwm2, valSpeed);
}

void parar() {
digitalWrite(in1, LOW);
digitalWrite(in2, LOW);
digitalWrite(in3, LOW);
digitalWrite(in4, LOW);
}

void adelante() {
SetSpeed(valSpeed);
digitalWrite(in1, HIGH);
digitalWrite(in2, LOW);
digitalWrite(in3, HIGH);
digitalWrite(in4, LOW);
}

void atras() {
SetSpeed(valSpeed);
digitalWrite(in1, LOW);
digitalWrite(in2, HIGH);
digitalWrite(in3, LOW);
digitalWrite(in4, HIGH);
}

void izquierda() {
SetSpeed(valSpeed);
digitalWrite(in1, LOW);
digitalWrite(in2, HIGH);
digitalWrite(in3, HIGH);
digitalWrite(in4, LOW);
}

void derecha() {
SetSpeed(valSpeed);
digitalWrite(in1, HIGH);
digitalWrite(in2, LOW);
digitalWrite(in3, LOW);
digitalWrite(in4, HIGH);
}

void setup() {
Serial.begin(115200);

pinMode(in1, OUTPUT);
pinMode(in2, OUTPUT);
pinMode(in3, OUTPUT);
pinMode(in4, OUTPUT);

ledcAttachChannel(pwm, 1000, 8, 0);
ledcAttachChannel(pwm2, 1000, 8, 1);

parar();

IronCar.begin("Minitur");

Serial.println("Minitur ready para Bluetooth");
}

void loop() {
if (IronCar.available() > 0) {
command = IronCar.read();

if (command == 'F') {
adelante();
}
else if (command == 'B') {
atras();
}
else if (command == 'L') {
izquierda();
}
else if (command == 'R') {
derecha();
}
else if (command == 'G') {
// Adelante izquierda: motor izquierdo más lento
ledcWrite(pwm, valSpeed / 4);
ledcWrite(pwm2, valSpeed);

digitalWrite(in1, HIGH);
digitalWrite(in2, LOW);
digitalWrite(in3, HIGH);
digitalWrite(in4, LOW);
}
else if (command == 'H') {
// Adelante derecha: motor derecho más lento
ledcWrite(pwm, valSpeed);
ledcWrite(pwm2, valSpeed / 4);

digitalWrite(in1, HIGH);
digitalWrite(in2, LOW);
digitalWrite(in3, HIGH);
digitalWrite(in4, LOW);
}
else if (command == 'I') {
// Atrás izquierda
ledcWrite(pwm, valSpeed / 4);
ledcWrite(pwm2, valSpeed);

digitalWrite(in1, LOW);
digitalWrite(in2, HIGH);
digitalWrite(in3, LOW);
digitalWrite(in4, HIGH);
}
else if (command == 'J') {
// Atrás derecha
ledcWrite(pwm, valSpeed);
ledcWrite(pwm2, valSpeed / 4);

digitalWrite(in1, LOW);
digitalWrite(in2, HIGH);
digitalWrite(in3, LOW);
digitalWrite(in4, HIGH);
}
else if (command == 'S') {
parar();
}
else if (command == '1') {
SetSpeed(65);
}
else if (command == '2') {
SetSpeed(130);
}
else if (command == '3') {
SetSpeed(195);
}
else if (command == '4') {
SetSpeed(255);
}
}
}
```

Este codigo fue para el ESP32 gestiona el control inalámbrico por Bluetooth de un carrito robot de dos motores DC mediante modulación por ancho de pulso (PWM).

**Funcionamiento:** Configura el microcontrolador como un dispositivo Bluetooth esclavo (IronCar) que escucha comandos de caracteres enviados desde una aplicación móvil. Dependiendo de la letra o número recibido, ejecuta rutinas de movimiento (avanzar, retroceder, giros en su propio eje o diagonales) y ajusta de manera dinámica la velocidad de los motores.

**Por qué fue útil:** Resultó fundamental para establecer la comunicación inalámbrica en tiempo real y lograr un control preciso de la velocidad y dirección del vehículo, permitiendo un manejo fluido y estable del carrito.


![Proyecto](recursos/imgs/Resultado.png)

Este fue el resultado final, el chasis fue hecho a tiempo y el carrito si destacó en el torneo.


# Proyecto final

# Sesion 15

## 1. Propuesta y Diagnóstico Inicial

Nuestro primer objetivo fue mejorar el chasis del carrito, ya que notamos que el diseño anterior tenía varias áreas de oportunidad. Entre los principales problemas detectados destacaba que la rueda delantera chocaba constantemente contra la estructura y, finalmente, el chasis terminó rompiéndose. Decidimos diseñar un chasis nuevo mediante dibujo asistido por computadora y mandarlo a fabricar por impresión.

En cuanto a la electrónica, el diseño del circuito ya estaba bien planteado, por lo que no requirió cambios mayores. Sin embargo, sí decidimos modificar y actualizar el código para adaptarlo a las nuevas pruebas y a la integración del sistema.

---

## 2. Plan de Trabajo (4 Sprints Semanales)

El desarrollo del proyecto se organizará en cuatro sprints semanales con criterios de avance claros:

- **Semana 1 — Cambiar el chasis:** Fabricar, ensamblar y validar el nuevo chasis impreso resolviendo el roce de la rueda delantera y asegurando la integridad mecánica del carrito.
- **Semana 2 — Revisar y ajustar el código:** Depurar y actualizar el código de control y comunicación para que funcione de manera estable con el hardware actual.
- **Semana 3 — Pruebas con el carrito, Visual Studio Code y cámara:** Realizar pruebas integradas conectando el carrito con la computadora en Visual Studio Code y la cámara para validar la lectura y respuesta del sistema.
- **Semana 4 — Pruebas finales del carrito:** Ejecutar las pruebas finales completas del carrito verificando su desempeño general y estabilidad antes de la entrega.

---

## 3. Riesgos y Plan B

- **Riesgo mecánico / desgaste del chasis:** Que alguna pieza del nuevo chasis impreso presente holguras, roce con las ruedas o fracturas durante las pruebas.
  - **Plan B:** Reforzar las zonas críticas o reimprimir la pieza afectada con ajustes rápidos en el modelo CAD.
- **Riesgo de conexión o latencia entre cámara, Visual Studio Code y carrito:** Que existan fallos de comunicación, pérdida de detección de cámara o comportamientos erráticos en el código durante las pruebas.
  - **Plan B:** Aislar cada módulo (cámara, código de control y enlace con el carrito) en pruebas por separado y mantener respaldos funcionales del código antes de integrar cambios.

---

## 4. Mejoras respecto al Proyecto 1

- [ ] Reemplazar el chasis roto por el nuevo diseño fabricado por impresión.
- [ ] Corregir la interferencia y los choques de la rueda delantera con el chasis.
- [ ] Verificar el montaje físico y la fijación de los componentes sobre la nueva estructura.
- [ ] Conservar la base del diseño del circuito que ya funcionaba correctamente y revisar conexiones.
- [ ] Actualizar y probar el código en conjunto con Visual Studio Code y la cámara.

![Proyecto final](recursos/imgs/carrofinal.jpeg)


# Sesión 16 — Revisión de Avance

## 1. Pruebas en Clase y Comportamiento del Carrito

Durante la clase realizamos pruebas con el código que habíamos trabajado previamente. Al inicio, el carrito no se movía, pero posteriormente comenzó a desplazars, sin embargo, su trayectoria presentaba un movimiento en zigzag.

Identificar ese movimiento en zigzag fue el principal punto a mejorar durante la sesión, ya que afecta la estabilidad y precisión del desplazamiento hacia el objetivo.



---

## 2. Seguimiento y Siguientes Pasos

- Al finalizar la sesión, un compañero se llevó el carrito para revisarlo a detalle y realizarle más pruebas.


# Sesión 17 — Entrega Final y Cierre del Proyecto

## 1. Pruebas Finales y Resultado del Proyecto

Durante esta sesión realizamos múltiples pruebas y ajustes hasta lograr que el sistema funcionara como esperábamos. Al final, el carrito logró moverse con rapidez y mucha precisión.

Un factor determinante para conseguir este resultado fue incorporar las medidas reales del carrito en el código. Mientras que el programa de Arduino ya estaba funcionando correctamente, el ajuste clave estuvo en el código de Visual Studio Code, donde se calibraron las dimensiones físicas, la escala en el piso (`escala_piso`) y los parámetros de control para que el desplazamiento fuera preciso. Tras estas modificaciones y pruebas, el proyecto quedó concluido.

---

## 2. Código en Visual Studio Code (Visión, Cinemática y Control)

El script en Python integra:

- **Parámetros físicos y geométricos:** Dimensiones del carrito (`RADIO_RUEDA = 3.25 cm`, `MITAD_DISTANCIA_RUEDAS = 5.25 cm`, `ALTO_CARRITO = 16.5 cm`, `LARGO_PESTANAS = 2.3 cm`), dimensiones del marcador ArUco (`DICT_6X6_250`, `ID_ROBOT = 67`) y distancia de agarre para la pelota.
- **Percepción y escala:** Detección de pelota verde en espacio HSV y detección del ArUco con compensación de altura (`ALTURA_CAMARA_CM = 150 cm`) para convertir píxeles a centímetros en el plano del piso.
- **Máquina de estados y control:** Selección de portería con clic y transición entre estados (`ACERCANDOSE`, `ALINEANDOSE`, `EMPUJANDO` y `PELOTA EN META`) con rampa de aceleración, limitación de giro y envío de velocidades por Bluetooth.

## Codigo de visual studio code

```
cpp
import cv2
import numpy as np
import serial
import math
import time

# ==========================================
# 1. CONFIGURACION
# ==========================================

CAMARA = 1  # 0 = camara integrada, 1 = webcam externa

PUERTO_COM = "COM9"   # Puerto Bluetooth de tu ESP32
BAUDIOS = 115200

ID_ROBOT = 67

ENABLE_MOTORS = True

# Correccion de cableado de motores (ver prueba con teclas P y G)
# >>> Pon aqui los valores que YA te funcionaron <<<
INTERCAMBIAR_MOTORES = True
INVERTIR_MOTORES = False

# ------------------------------------------
# Medidas del carrito (cm) - tomadas del plano
# ------------------------------------------
RADIO_RUEDA = 3.25              # rueda de 65 mm
MITAD_DISTANCIA_RUEDAS = 5.25   # 130 mm total - ancho de rueda -> 105 mm entre centros
ALTO_CARRITO = 16.5             # 165 mm: el ArUco va a esta altura
LARGO_PESTANAS = 2.3            # 23.06 mm: lo que sobresalen las pestanas

# ------------------------------------------
# ArUco y pelota (MIDELOS y corrige si hace falta)
# ------------------------------------------
LADO_ARUCO_CM = 11.5            # lado del cuadro NEGRO del ArUco
CENTRO_ARUCO_A_PUNTAS_CM = 10.6 # del centro del ArUco a la punta de las pestanas
DIAMETRO_PELOTA_CM = 5.0
PUNTAS_A_FONDO_CM = 4.9         # de la punta de las pestanas al fondo de la curva
                                # donde se apoya la pelota (detalle A del plano)

ALTURA_CAMARA_CM = 150          # del piso a la camara (0 = sin correccion de altura)

# Donde queda el centro de la pelota cuando ya esta agarrada (desde el centro del ArUco)
CENTRO_ARUCO_A_AGARRE_CM = (
    CENTRO_ARUCO_A_PUNTAS_CM - (PUNTAS_A_FONDO_CM - DIAMETRO_PELOTA_CM / 2)
)

# ------------------------------------------
# Velocidades (cm/s)
# ------------------------------------------
VELOCIDAD_MAXIMA = 10.0         # rad/s por rueda (igual que en el ESP32)

VEL_ACERCAMIENTO_MAX = 25.0     # lejos de la pelota
VEL_ZONA_LENTA = 9.0            # ya cerca del punto naranja
ZONA_LENTA_CM = 20.0            # a partir de aqui frena

VEL_CAPTURA = 7.0               # mientras la pelota entra entre las pestanas
VEL_EMPUJE = 22.0               # con la pelota agarrada, rumbo a la porteria
ZONA_LENTA_META_CM = 25.0       # cerca de la porteria vuelve a frenar

ACELERACION_MAX = 40.0          # cm/s^2: arranques suaves (frenar si es inmediato)

GIRO_MAX = 3.0                  # rad/s de giro al acercarse
GIRO_MAX_PRECISO = 1.8          # rad/s al alinearse y al empujar

# Control
KP_DISTANCIA = 1.2              # cm/s por cada cm que falta
KP_ANGULO = 1.1

# ------------------------------------------
# Distancias de la maniobra (cm)
# ------------------------------------------
DISTANCIA_APROXIMACION_CM = 8.0 # punto naranja: centro de la pelota -> puntas de las pestanas
DISTANCIA_LLEGADA_CM = 2.5      # que tan cerca del punto naranja debe quedar
TOLERANCIA_AGARRE_CM = 2.5      # la pelota ya esta en la curva de las pestanas
MARGEN_PERDIDA_CM = 5.0         # tolerancia extra antes de decidir que perdio la pelota
DISTANCIA_META_CM = 5.0         # pelota-porteria para considerar gol

# Angulos (radianes)
ERROR_ALINEADO = 0.12           # ~7 grados
DESVIO_MAXIMO = 0.6

FRAMES_MEMORIA_PELOTA = 15

# ==========================================
# 2. VARIABLES
# ==========================================

objetivo = None
conexion = None

estado_control = "ACERCANDOSE"

ultima_pelota = None
frames_sin_pelota = 0

v_actual = 0.0
tiempo_anterior = time.time()

# ==========================================
# 3. FUNCIONES
# ==========================================

def limitar(valor, minimo, maximo):
    return max(minimo, min(valor, maximo))


def normalizar_angulo(angulo):
    while angulo > math.pi:
        angulo -= 2 * math.pi
    while angulo < -math.pi:
        angulo += 2 * math.pi
    return angulo


def enviar_motores(izquierda, derecha):
    if INTERCAMBIAR_MOTORES:
        izquierda, derecha = derecha, izquierda
    if INVERTIR_MOTORES:
        izquierda, derecha = -izquierda, -derecha

    if ENABLE_MOTORS and conexion is not None:
        mensaje = f"{izquierda:.2f},{derecha:.2f}\n"
        try:
            conexion.write(mensaje.encode())
        except serial.SerialTimeoutException:
            pass


def detener():
    global v_actual
    v_actual = 0.0
    enviar_motores(0, 0)


def ruedas(velocidad, omega):
    """velocidad (cm/s) y omega (rad/s) -> rad/s de cada rueda.
    Si una rueda se pasa del maximo, escala ambas para conservar la curva."""
    izquierda = (velocidad - omega * MITAD_DISTANCIA_RUEDAS) / RADIO_RUEDA
    derecha = (velocidad + omega * MITAD_DISTANCIA_RUEDAS) / RADIO_RUEDA

    mayor = max(abs(izquierda), abs(derecha))
    if mayor > VELOCIDAD_MAXIMA:
        factor = VELOCIDAD_MAXIMA / mayor
        izquierda *= factor
        derecha *= factor

    return izquierda, derecha


def rampa(v_deseada, dt):
    """Acelera de forma gradual; frena de inmediato."""
    global v_actual
    if v_deseada > v_actual:
        v_actual = min(v_deseada, v_actual + ACELERACION_MAX * dt)
    else:
        v_actual = v_deseada
    return v_actual


def control_angular(error, giro_max):
    if abs(error) < 0.04:
        return 0.0
    return limitar(KP_ANGULO * error, -giro_max, giro_max)


def punto_adelante(rx, ry, theta, distancia_px):
    return (
        int(rx + distancia_px * math.cos(theta)),
        int(ry - distancia_px * math.sin(theta))
    )


def angulo_hacia(x0, y0, x1, y1):
    # El eje Y de la imagen va hacia abajo, por eso se invierte
    return math.atan2(-(y1 - y0), x1 - x0)


def escala_piso(lado_px):
    """Pixeles por cm en el PISO, usando el tamano del ArUco.
    El ArUco esta a ALTO_CARRITO cm de altura y se ve mas grande que algo
    en el piso; esta correccion lo compensa."""
    px_por_cm = lado_px / LADO_ARUCO_CM
    if ALTURA_CAMARA_CM > ALTO_CARRITO:
        px_por_cm *= (ALTURA_CAMARA_CM - ALTO_CARRITO) / ALTURA_CAMARA_CM
    return px_por_cm


# ==========================================
# 4. DETECCION DE PELOTA VERDE
# ==========================================

def detectar_pelota(frame):

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    verde_min = np.array([35, 40, 40], dtype=np.uint8)
    verde_max = np.array([105, 255, 255], dtype=np.uint8)

    mascara = cv2.inRange(hsv, verde_min, verde_max)

    kernel = np.ones((5, 5), np.uint8)
    mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
    mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)

    contornos, _ = cv2.findContours(
        mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    pelota = None
    area_mayor = 300

    for contorno in contornos:
        area = cv2.contourArea(contorno)
        if area > area_mayor:
            M = cv2.moments(contorno)
            if M["m00"] != 0:
                x = int(M["m10"] / M["m00"])
                y = int(M["m01"] / M["m00"])
                pelota = (x, y)
                area_mayor = area

    return pelota, mascara


# ==========================================
# 5. DETECCION DEL ARUCO
# ==========================================

diccionario = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
parametros = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(diccionario, parametros)


def detectar_robot(frame):

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    esquinas, ids, _ = detector.detectMarkers(gris)

    if ids is None:
        return None

    for i, identificador in enumerate(ids.flatten()):
        if identificador == ID_ROBOT:

            puntos = esquinas[i][0]

            centro_x = int(np.mean(puntos[:, 0]))
            centro_y = int(np.mean(puntos[:, 1]))

            arriba_x = (puntos[0][0] + puntos[1][0]) / 2
            arriba_y = (puntos[0][1] + puntos[1][1]) / 2

            dx = arriba_x - centro_x
            dy = centro_y - arriba_y

            theta = math.atan2(dy, dx)

            lado = np.mean([
                np.linalg.norm(puntos[j] - puntos[(j + 1) % 4]) for j in range(4)
            ])

            return centro_x, centro_y, theta, puntos, lado

    return None


# ==========================================
# 6. SELECCION DE PORTERIA
# ==========================================

def clic_meta(event, x, y, flags, param):
    global objetivo, estado_control
    if event == cv2.EVENT_LBUTTONDOWN:
        objetivo = (x, y)
        estado_control = "ACERCANDOSE"
        print("Porteria seleccionada:", objetivo)


# ==========================================
# 7. CONEXION BLUETOOTH
# ==========================================

if ENABLE_MOTORS:
    try:
        conexion = serial.Serial(
            PUERTO_COM, BAUDIOS, timeout=0.05, write_timeout=0.05
        )
        time.sleep(2)
        print("Bluetooth conectado correctamente.")
    except serial.SerialException as error:
        print("Error de Bluetooth:", error)
        print("Revisa el puerto COM.")
        raise SystemExit


# ==========================================
# 8. INICIAR CAMARA
# ==========================================

camara = cv2.VideoCapture(CAMARA, cv2.CAP_DSHOW)

if not camara.isOpened():
    print("No se pudo abrir la camara.")
    if conexion is not None:
        conexion.close()
    raise SystemExit

cv2.namedWindow("Carrito autonomo")
cv2.setMouseCallback("Carrito autonomo", clic_meta)

print("Camara iniciada.")
print("Selecciona la porteria con un clic.")
print("Presiona Q para salir.")
print("Presiona R para borrar la porteria.")
print("Pruebas: P = avanzar, G = girar a la izquierda.")
print(f"Agarre a {CENTRO_ARUCO_A_AGARRE_CM:.1f} cm del centro del ArUco.")


# ==========================================
# 9. BUCLE PRINCIPAL
# ==========================================

try:

    while True:

        correcto, frame = camara.read()
        if not correcto:
            detener()
            continue

        ahora = time.time()
        dt = limitar(ahora - tiempo_anterior, 0.0, 0.1)
        tiempo_anterior = ahora

        pelota, mascara = detectar_pelota(frame)
        robot = detectar_robot(frame)

        # --- Escala y puntos del frente del carrito
        punto_frente = None
        punto_agarre = None
        px_por_cm = None
        if robot is not None:
            rx, ry, theta, puntos, lado = robot
            px_por_cm = escala_piso(lado)
            punto_frente = punto_adelante(rx, ry, theta, CENTRO_ARUCO_A_PUNTAS_CM * px_por_cm)
            punto_agarre = punto_adelante(rx, ry, theta, CENTRO_ARUCO_A_AGARRE_CM * px_por_cm)

        # --- Memoria de la pelota
        pelota_recordada = False
        if pelota is None and estado_control == "EMPUJANDO" and punto_agarre is not None:
            # La pelota esta entre las pestanas y no se ve: suponer que sigue ahi
            pelota = punto_agarre
            pelota_recordada = True
        elif pelota is not None:
            ultima_pelota = pelota
            frames_sin_pelota = 0
        else:
            frames_sin_pelota += 1
            if ultima_pelota is not None and frames_sin_pelota <= FRAMES_MEMORIA_PELOTA:
                pelota = ultima_pelota
                pelota_recordada = True

        # --- Dibujos
        if pelota is not None:
            color = (0, 140, 0) if pelota_recordada else (0, 255, 0)
            cv2.circle(frame, pelota, 8, color, -1)
            cv2.putText(frame, "PELOTA", (pelota[0] + 10, pelota[1]),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

        if objetivo is not None:
            cv2.circle(frame, objetivo, 10, (255, 0, 0), -1)
            cv2.putText(frame, "PORTERIA", (objetivo[0] + 10, objetivo[1]),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

        if robot is not None:
            rx, ry, theta, puntos, lado = robot
            cv2.polylines(frame, [puntos.astype(np.int32)], True, (255, 255, 0), 2)
            cv2.circle(frame, (rx, ry), 6, (255, 255, 0), -1)
            cv2.arrowedLine(frame, (rx, ry), punto_frente, (255, 255, 0), 3)
            cv2.circle(frame, punto_agarre, 6, (203, 102, 255), -1)   # rosa: agarre
            cv2.circle(frame, punto_frente, 7, (255, 0, 255), -1)     # morado: puntas
            cv2.putText(frame, f"ID {ID_ROBOT}", (rx + 10, ry - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

        # ==================================
        # CONTROL AUTONOMO POR ESTADOS
        # ==================================

        if robot is not None and pelota is not None and objetivo is not None:

            rx, ry, theta, puntos, lado = robot
            cm_por_px = 1.0 / px_por_cm
            bx, by = pelota
            gx, gy = objetivo

            v_deseada = 0.0
            omega = 0.0
            error = 0.0
            distancia_info = 0.0

            # Vector pelota -> porteria (Y invertida)
            dx = gx - bx
            dy = by - gy
            distancia_meta_cm = math.hypot(dx, dy) * cm_por_px

            if distancia_meta_cm < DISTANCIA_META_CM:
                estado_control = "PELOTA EN META"

            if estado_control != "PELOTA EN META":

                norma = math.hypot(dx, dy)
                ux = dx / norma
                uy = dy / norma

                # Punto naranja: donde deben quedar las PUNTAS de las pestanas
                atras_puntas = DISTANCIA_APROXIMACION_CM * px_por_cm
                punto_acercamiento = (
                    int(bx - ux * atras_puntas),
                    int(by + uy * atras_puntas)
                )

                # Donde debe quedar el CENTRO del ArUco
                atras_centro = (DISTANCIA_APROXIMACION_CM + CENTRO_ARUCO_A_PUNTAS_CM) * px_por_cm
                centro_objetivo = (
                    int(bx - ux * atras_centro),
                    int(by + uy * atras_centro)
                )

                distancia_acercamiento_cm = math.hypot(
                    centro_objetivo[0] - rx, centro_objetivo[1] - ry
                ) * cm_por_px

                distancia_pelota_cm = math.hypot(
                    bx - punto_agarre[0], by - punto_agarre[1]
                ) * cm_por_px

                angulo_acercamiento = angulo_hacia(rx, ry, *centro_objetivo)
                angulo_pelota = angulo_hacia(rx, ry, bx, by)
                angulo_porteria = math.atan2(dy, dx)

                if estado_control == "ACERCANDOSE":

                    error = normalizar_angulo(angulo_acercamiento - theta)
                    distancia_info = distancia_acercamiento_cm

                    if distancia_acercamiento_cm < DISTANCIA_LLEGADA_CM:
                        estado_control = "ALINEANDOSE"
                    else:
                        # Perfil de velocidad: rapido lejos, lento cerca
                        v_deseada = min(VEL_ACERCAMIENTO_MAX,
                                        KP_DISTANCIA * distancia_acercamiento_cm)
                        if distancia_acercamiento_cm < ZONA_LENTA_CM:
                            v_deseada = min(v_deseada, VEL_ZONA_LENTA)

                        if abs(error) > 0.65:
                            v_deseada = 0.0       # primero girar
                        else:
                            v_deseada *= max(0.25, math.cos(error))

                        omega = control_angular(error, GIRO_MAX)

                elif estado_control == "ALINEANDOSE":

                    error = normalizar_angulo(angulo_pelota - theta)
                    distancia_info = distancia_acercamiento_cm

                    if distancia_acercamiento_cm > DISTANCIA_LLEGADA_CM * 3:
                        estado_control = "ACERCANDOSE"
                    elif abs(error) < ERROR_ALINEADO:
                        estado_control = "EMPUJANDO"
                    else:
                        omega = control_angular(error, GIRO_MAX_PRECISO)

                elif estado_control == "EMPUJANDO":

                    error = normalizar_angulo(angulo_pelota - theta)
                    desvio = normalizar_angulo(angulo_pelota - angulo_porteria)
                    distancia_info = distancia_pelota_cm

                    distancia_perdida_cm = (
                        DISTANCIA_APROXIMACION_CM
                        + (CENTRO_ARUCO_A_PUNTAS_CM - CENTRO_ARUCO_A_AGARRE_CM)
                        + MARGEN_PERDIDA_CM
                    )

                    if distancia_pelota_cm > distancia_perdida_cm or abs(desvio) > DESVIO_MAXIMO:
                        estado_control = "ACERCANDOSE"
                    else:
                        if distancia_pelota_cm > TOLERANCIA_AGARRE_CM:
                            # Todavia no la agarra: llegar despacio para no golpearla
                            v_deseada = VEL_CAPTURA
                        else:
                            # Ya la tiene: acelerar, y frenar al acercarse a la porteria
                            v_deseada = limitar(
                                VEL_EMPUJE * distancia_meta_cm / ZONA_LENTA_META_CM,
                                VEL_CAPTURA, VEL_EMPUJE
                            )

                        v_deseada *= max(0.3, math.cos(error))
                        omega = control_angular(error, GIRO_MAX_PRECISO)

                cv2.circle(frame, punto_acercamiento, 8, (0, 165, 255), -1)

            v = rampa(v_deseada, dt)
            izquierda, derecha = ruedas(v, omega)
            enviar_motores(izquierda, derecha)

            print(
                "ESTADO:", estado_control,
                "DIST(cm):", round(distancia_info, 1),
                "ERROR:", round(error, 3),
                "V:", round(v, 1),
                "IZQ:", round(izquierda, 2),
                "DER:", round(derecha, 2)
            )

            cv2.putText(frame, estado_control, (20, 35),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            cv2.putText(frame, f"{px_por_cm:.1f} px/cm", (20, 65),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        else:
            detener()
            cv2.putText(frame, "ESPERANDO DETECCIONES", (20, 35),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        cv2.imshow("Carrito autonomo", frame)
        cv2.imshow("Mascara verde", mascara)

        tecla = cv2.waitKey(1) & 0xFF

        if tecla == ord('q'):
            break

        # PRUEBAS: P = avanzar 0.7 s, G = girar a la izquierda 0.7 s
        if tecla in (ord('p'), ord('g')):
            estado_control = "ACERCANDOSE"
            fin = time.time() + 0.7
            while time.time() < fin:
                if tecla == ord('p'):
                    enviar_motores(4, 4)
                else:
                    enviar_motores(-4, 4)
                time.sleep(0.05)
            detener()

        if tecla == ord('r'):
            objetivo = None
            estado_control = "ACERCANDOSE"
            detener()

finally:
    detener()
    camara.release()
    cv2.destroyAllWindows()
    if conexion is not None:
        conexion.close()
    print("Programa finalizado.")

```

Codigo del arduino.
El firmware del ESP32 recibe las velocidades angulares por Bluetooth ("izq,der\n") y controla ambos motores mediante PWM (ledcAttachChannel / ledcWriteChannel), aplicando un umbral mínimo (PWM_MINIMO = 100) para vencer la zona muerta de giro, saturación a 255 a partir de VELOCIDAD_PWM_COMPLETO = 7.0 rad/s y frenado automático si pasan más de 500 ms sin comandos.


```
BluetoothSerial SerialBT;

// Motor A (izquierdo)
const int AIN1 = 26;
const int AIN2 = 27;
const int PWMA = 14;

// Motor B (derecho)
const int BIN1 = 25;
const int BIN2 = 33;
const int PWMB = 32;

// PWM
const int CANAL_A = 0;
const int CANAL_B = 1;
const int FRECUENCIA = 1000;
const int RESOLUCION = 8;

// Velocidad maxima que acepta: rad/s
const float VELOCIDAD_MAXIMA = 10.0;

// Velocidad (rad/s) a partir de la cual se da PWM COMPLETO (255).
// Antes era 10: el carrito casi nunca llegaba a 255.
// Mas bajo = el carrito llega a toda potencia con comandos mas chicos.
const float VELOCIDAD_PWM_COMPLETO = 7.0;

// PWM minimo para que la rueda REALMENTE gire (ajustalo entre 70 y 120).
const int PWM_MINIMO = 100;

// Pon true para ver en el Monitor Serie que PWM recibe cada motor
const bool DEBUG = false;

unsigned long ultimoComando = 0;

int controlarMotor(float velocidad, int pin1, int pin2, int canal) {

  velocidad = constrain(velocidad, -VELOCIDAD_MAXIMA, VELOCIDAD_MAXIMA);

  if (velocidad > 0.05) {
    digitalWrite(pin1, HIGH);
    digitalWrite(pin2, LOW);
  }
  else if (velocidad < -0.05) {
    digitalWrite(pin1, LOW);
    digitalWrite(pin2, HIGH);
  }
  else {
    digitalWrite(pin1, LOW);
    digitalWrite(pin2, LOW);
    ledcWriteChannel(canal, 0);
    return 0;
  }

  // 0..VELOCIDAD_PWM_COMPLETO  ->  PWM_MINIMO..255  (de ahi para arriba, 255)
  int pwm = PWM_MINIMO +
            (int)(fabs(velocidad) * (255 - PWM_MINIMO) / VELOCIDAD_PWM_COMPLETO);
  pwm = constrain(pwm, 0, 255);

  ledcWriteChannel(canal, pwm);
  return pwm;
}

void detenerMotores() {
  controlarMotor(0, AIN1, AIN2, CANAL_A);
  controlarMotor(0, BIN1, BIN2, CANAL_B);
}

void setup() {

  Serial.begin(115200);

  pinMode(AIN1, OUTPUT);
  pinMode(AIN2, OUTPUT);
  pinMode(BIN1, OUTPUT);
  pinMode(BIN2, OUTPUT);

  ledcAttachChannel(PWMA, FRECUENCIA, RESOLUCION, CANAL_A);
  ledcAttachChannel(PWMB, FRECUENCIA, RESOLUCION, CANAL_B);

  detenerMotores();

  SerialBT.begin("Carrito");
  SerialBT.setTimeout(30);

  Serial.println("Carrito listo");
  Serial.println("Bluetooth: Carrito");
}

void loop() {

  // Leer todas las lineas pendientes y quedarse con la mas reciente
  bool hayComando = false;
  float izquierda = 0, derecha = 0;

  while (SerialBT.available()) {
    String datos = SerialBT.readStringUntil('\n');
    float iz, de;
    if (sscanf(datos.c_str(), "%f,%f", &iz, &de) == 2) {
      izquierda = iz;
      derecha = de;
      hayComando = true;
    }
  }

  if (hayComando) {
    int pwmA = controlarMotor(izquierda, AIN1, AIN2, CANAL_A);
    int pwmB = controlarMotor(derecha, BIN1, BIN2, CANAL_B);
    ultimoComando = millis();

    if (DEBUG) {
      Serial.print("PWM A: ");
      Serial.print(pwmA);
      Serial.print("  PWM B: ");
      Serial.println(pwmB);
    }
  }

  // Seguridad: detener si se pierde la comunicacion
  if (millis() - ultimoComando > 500) {
    detenerMotores();
  }
}
```


[Ver demostración en video del carro]()


## Reflexión Final

El proyecto estuvo muy entretenido y nos sirvió muchísimo como introducción a la carrera. Aprendimos en la práctica sobre control, código, circuitos y Bluetooth, y como equipo nos coordinamos muy bien.




## Empezar rápido (3 pasos)

1. **Edita el nombre del sitio** en `mkdocs.yml`:
   ```yaml
   site_name: Documentación del Curso
   theme: yellow
     name: material