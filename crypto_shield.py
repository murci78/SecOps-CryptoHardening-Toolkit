#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TOOLKIT DE CRIPTOGRAFÍA, INTEGRIDAD Y HARDENING (SecOps-CryptoHardening-Toolkit)
Materia aplicada: Kali File Hashing, Integridad de Archivos y Criptografía.
Autora: murci78
Año: 2026
"""

import os
import hashlib  # Librería nativa de Python para el cálculo de hashes (MD5, SHA-1, SHA-256)
import rsa # Cifrado asimétrico


def calcular_hash_archivo(ruta_archivo):
    """
    Función que lee un archivo en formato binario y calcula su huella digital (Hash)
    utilizando el algoritmo SHA-256 para garantizar que el archivo no ha sido alterado.
    """
    # El algoritmo SHA-256 genera una cadena única de 64 caracteres hexadecimales
    sha256_hash = hashlib.sha256()
    
    try:
        # Abrimos el archivo en modo 'rb' (Read Binary) para asegurar que leemos los bits reales
        # independientemente de si es un texto, una imagen o un ejecutable de Linux.
        with open(ruta_archivo, "rb") as f:
            # Leemos el archivo en bloques (chunks) de 4096 bytes. 
            # Esto evita que la memoria RAM se sature si el archivo es extremadamente grande.
            for bloque in iter(lambda: f.read(4096), b""):
                sha256_hash.update(bloque) # Vamos alimentando el algoritmo con cada bloque de bits
        
        # Devolvemos el hash final en formato legible (hexadecimal)
        return sha256_hash.hexdigest()
        
    except FileNotFoundError:
        print(f"\nERROR: El archivo en la ruta '{ruta_archivo}' no existe.")
        return None
    except Exception as e:
        print(f"\n ERROR inesperado al leer el archivo: {e}")
        return None

def modulo_verificar_integridad():
    """
    Módulo interactivo para que el usuario calcule el hash actual de un archivo
    o lo compare con un hash conocido para auditar si ha sido modificado (Hardening).
    """
    print("\n" + "="*50)
    print("      MÓDULO 1: VERIFICADOR DE INTEGRIDAD (SHA-256)      ")
    print("="*50)
    
    ruta = input("\n Introduce la ruta completa del archivo a auditar: ").strip()
    
    # Ejecutamos la función de cálculo
    hash_resultado = calcular_hash_archivo(ruta)
    
    if hash_resultado:
        print(f"\n Hash SHA-256 calculado con éxito:")
        print(f"    {hash_resultado}")
        
        print("\n¿Qué deseas hacer ahora?")
        print("1. Comparar con un Hash conocido (Auditoría de alteración)")
        print("2. Volver al menú principal")
        
        opcion = input("\n Selecciona una opción: ").strip()
        
        if opcion == "1":
            hash_conocido = input(" Pega el Hash SHA-256 original para comparar: ").strip()
            
            # En ciberseguridad, comparamos siempre en minúsculas para evitar falsos negativos
            if hash_resultado.lower() == hash_conocido.lower():
                print("\n INTEGRIDAD VERIFICADA]: Los hashes coinciden a la perfección.")
                print("   El archivo está limpio y no ha sufrido ninguna modificación.")
            else:
                print("\n[ALERTA DE SEGURIDAD]: ¡LOS HASHES NO COINCIDEN!")
                print("   El archivo ha sido alterado, corrompido o manipulado ilegalmente.")
                
    input("\n[Presiona Intro para continuar...]")

def modulo_criptografia_rsa():
    """
    [MÓDULO 2] Demostración clara de Cifrado Asimétrico (Teoría de Hacking Ético).
    Genera llaves, cifra un secreto y lo descifra de forma totalmente transparente.
    """
    print("\n" + "="*55)
    print("      MÓDULO 2: GESTIÓN DE CRIPTOGRAFÍA ASIMÉTRICA (RSA)      ")
    print("="*55)
    
    print("\n Generando llaves RSA de 2048 bits (Seguridad estándar industrial)...")
    
    # El comando rsa.newkeys nos genera el par de claves de forma matemática en memoria
    llave_publica, llave_privada = rsa.newkeys(2048)
    
    # Mostramos la llave pública formateada en pantalla de forma elegante (formato PKCS1/PEM)
    print("\n[ KEYGEN EXITOSO] Tu Llave Pública (la que compartes con el mundo) es:")
    print(llave_publica.save_pkcs1().decode('utf-8'))
    
    print("-" * 55)
    secreto_original = input("[>] Introduce un texto secreto para proteger (ej. Token de Nube): ").strip()
    
    # Explicación clave para entrevistas: Los algoritmos cifran bits, pasamos el string a bytes
    bytes_secreto = secreto_original.encode('utf-8')
    
    # --- CIFRADO ---
    # Usamos la LLAVE PÚBLICA para convertir los bytes limpios en un bloque oculto e ilegible
    bytes_cifrados = rsa.encrypt(bytes_secreto, llave_publica)
    
    print("\n[TEXTO CIFRADO EN TRÁNSITO] Tu mensaje transformado a Hexadecimal:")
    print(f"     {bytes_cifrados.hex()}")
    print("\nSi un atacante intercepta esto en la red, solo verá ruido matemático indescifrable.")
    
    input("\n[Presiona Intro para descifrar usando la LLAVE PRIVADA guardada en local...]")
    
    # --- DESCIFRADO ---
    # Usamos la LLAVE PRIVADA (que solo nosotros poseemos) para revertir la ecuación y recuperar los bytes
    bytes_descifrados = rsa.decrypt(bytes_cifrados, llave_privada)
    
    # Convertimos los bytes recuperados de vuelta a texto legible en español
    texto_recuperado = bytes_descifrados.decode('utf-8')
    
    print("\n[TEXTO DESCIFRADO CON ÉXITO]:")
    print(f"     Mensaje original recuperado: {texto_recuperado}")
    
    input("\n[Presiona Intro para regresar al menú principal...]")

def modulo_hardening_veracrypt():
    """
    [MÓDULO 3] Consultor Técnico Avanzado de Hardening Físico y Modelos Cloud.
    Sustituye la ejecución de herramientas pesadas por una guía interactiva de SecOps.
    """
    print("\n" + "="*72)
    print("      MÓDULO 3: CONSULTORÍA DE HARDENING DE DISCO (VERACRYPT) & CLOUD      ")
    print("="*72)
    
    print("\nCONCEPTO CLAVE: Protección de Datos en Reposo (Data at Rest)")
    print("   Implementar cifrado de disco completo (FDE) garantiza que si un atacante")
    print("   accede físicamente al hardware (robo de portátil/servidor), los datos sean ilegibles.")
    
    print("\n MEJORES PRÁCTICAS CON VERACRYPT (HARDENING LOCAL):")
    print("   1. Algoritmos de Cifrado: Configurar AES-256 o cascadas simétricas (AES-Twofish).")
    print("   2. Funciones de Derivación: Forzar el uso de PBKDF2 con Hashing robusto (SHA-512).")
    print("   3. Volúmenes Ocultos: Implementar 'Negación Plausible' creando un contenedor")
    print("      secreto protegido dentro de un contenedor visible común.")
    
    print("\n RELACIÓN CON MODELOS DE RESPONSABILIDAD COMPARTIDA EN LA NUBE:")
    print("-" * 72)
    print("   * Entornos IaaS (Infraestructura como Servicio):")
    print("     TÚ eres el administrador. Eres responsable de activar el cifrado de volumen")
    print("     (ej. AWS EBS con llaves KMS) y del hardening interno del Sistema Operativo.")
    print("   * Entornos PaaS / SaaS (Plataforma y Software como Servicio):")
    print("     La seguridad física del disco recae en el proveedor (ej. Amazon/Google).")
    print("     Tu foco de SecOps se desplaza a proteger el acceso y cifrar a nivel de datos")
    print("     en la aplicación (utilizando llaves de infraestructura como el Módulo 2 RSA).")
    print("-" * 72)
    
    input("\n[Presiona Intro para regresar al menú principal...]")   

def mostrar_menu():
    """
    Dibuja el panel de control interactivo en la terminal de Kali.
    """
    while True:
        # Limpiamos la pantalla para que quede un diseño profesional
        os.system('clear')
        
        print("="*60)
        print("     SECOPS CRYPTO-HARDENING TOOLKIT - PANEL TÁCTICO  ")
        print("="*60)
        print(" [1] Auditar Integridad de Archivos (Kali File Hashing)")
        print(" [2] Gestión de Criptografía Asimétrica (Módulo RSA)")
        print(" [3] Guía Técnica de Hardening de Disco (VeraCrypt)")
        print(" [4] Salir del Toolkit")
        print("="*60)
        
        opcion = input("\n Selecciona una opción del panel: ").strip()
        
        if opcion == "1":
            modulo_verificar_integridad()
        elif opcion == "2":
            modulo_criptografia_rsa()
        elif opcion == "3":
            modulo_hardening_veracrypt()
        elif opcion == "4":
            print("\nCerrando el Toolkit de seguridad. ¡Sistema protegido!\n")
            break
        else:
            input("\nOpción no válida. Presiona Intro para volver a intentar...")

# Punto de entrada estándar de Python para ejecutar el script
if __name__ == "__main__":
    mostrar_menu()