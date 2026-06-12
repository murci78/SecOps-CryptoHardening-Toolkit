# SecOps Crypto-Hardening Toolkit

Este repositorio contiene un panel interactivo táctil desarrollado en **Python 3** diseñado para la auditoría de integridad de archivos locales y la simulación de criptografía asimétrica. El proyecto compila y aplica de forma práctica los conceptos avanzados de hardening de sistemas, criptografía y modelos de responsabilidad en la nube.

---

##  Módulos de la Herramienta

### 1. Verificador de Integridad (Kali File Hashing)
* Permite calcular la huella digital **SHA-256** de cualquier archivo crítico del sistema (como `/etc/passwd`).
* Implementa lectura eficiente en bloques binarios de `4096 bytes` para optimizar el uso de memoria RAM.
* Incluye una función de comparación forense para auditar alteraciones o la inyección de código malicioso.

### 2. Gestión de Criptografía Asimétrica (Módulo RSA)
* Generación en caliente de un par de llaves criptográficas (Pública y Privada) con una longitud segura de **2048 bits**.
* Simulación de cifrado de datos en tránsito utilizando la clave pública (transformación a formato hexadecimal).
* Descifrado local utilizando la clave privada correspondiente para recuperar la información íntegra.

### 3. Consultoría de Hardening de Disco (VeraCrypt) & Cloud
* Guía de cumplimiento técnico para desplegar cifrado de disco completo (**FDE**) mediante VeraCrypt, justificando algoritmos como AES-256 y volúmenes ocultos.
* Análisis de la seguridad del almacenamiento según el modelo de responsabilidad compartida en entornos **IaaS, PaaS y SaaS**.

---

## 🚀 Instalación y Ejecución

Asegúrate de contar con la librería estándar de aprendizaje `rsa` instalada en tu entorno Linux antes de arrancar el toolkit:

```bash
# Instalar dependencia en sistemas basados en Debian/Kali
sudo apt install python3-rsa -y

# Clonar el repositorio
git clone [https://github.com/murci78/SecOps-CryptoHardening-Toolkit.git](https://github.com/murci78/SecOps-CryptoHardening-Toolkit.git)
cd SecOps-CryptoHardening-Toolkit

# Dar permisos de ejecución e iniciar el panel
chmod +x crypto_shield.py
python3 crypto_shield.py
