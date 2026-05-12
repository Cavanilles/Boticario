"""
Validadores de datos para la aplicación
"""
import re
from datetime import datetime

class Validadores:
    """Clase con métodos estáticos para validación de datos"""
    
    @staticmethod
    def validar_dni(dni):
        """Valida un DNI español"""
        if not dni or len(dni) < 8:
            return False
        
        pattern = r'^[0-9]{8}[A-Z]$'
        return re.match(pattern, dni.upper()) is not None
    
    @staticmethod
    def validar_email(email):
        """Valida un email"""
        if not email:
            return True  # Email opcional
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validar_telefono(telefono):
        """Valida un número de teléfono"""
        if not telefono:
            return True  # Teléfono opcional
        
        # Aceptar números con +, -, espacios y dígitos
        pattern = r'^[\+]?[0-9\s\-]{8,}$'
        return re.match(pattern, telefono) is not None
    
    @staticmethod
    def validar_whatsapp(whatsapp):
        """Valida un número de WhatsApp"""
        if not whatsapp:
            return True  # WhatsApp opcional
        
        # Similar a teléfono, preferentemente con código de país
        pattern = r'^[\+]?[0-9\s\-]{8,}$'
        return re.match(pattern, whatsapp) is not None
    
    @staticmethod
    def validar_nombre(nombre):
        """Valida un nombre"""
        if not nombre or len(nombre) < 2:
            return False
        
        # Permitir letras, espacios y algunos caracteres especiales
        pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\-\.]+$'
        return re.match(pattern, nombre) is not None
    
    @staticmethod
    def validar_fecha(fecha_str, formato='%Y-%m-%d'):
        """Valida una fecha en formato específico"""
        try:
            datetime.strptime(fecha_str, formato)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def normalizar_telefono(telefono):
        """Normaliza un número de teléfono"""
        if not telefono:
            return ""
        
        # Remover espacios y guiones
        normalizado = re.sub(r'[\s\-]', '', telefono)
        
        # Asegurar que comienza con +
        if not normalizado.startswith('+'):
            normalizado = '+34' + normalizado if not normalizado.startswith('0') else '+34' + normalizado[1:]
        
        return normalizado
    
    @staticmethod
    def validar_codigo_postal(codigo):
        """Valida un código postal español"""
        if not codigo:
            return True  # Opcional
        
        pattern = r'^[0-9]{5}$'
        return re.match(pattern, codigo) is not None
    
    @staticmethod
    def validar_paciente_datos(nombre, dni, telefono, whatsapp, email):
        """Valida todos los datos necesarios de un paciente"""
        errores = []
        
        if not Validadores.validar_nombre(nombre):
            errores.append("Nombre inválido")
        
        if not Validadores.validar_dni(dni):
            errores.append("DNI inválido")
        
        if telefono and not Validadores.validar_telefono(telefono):
            errores.append("Teléfono inválido")
        
        if whatsapp and not Validadores.validar_whatsapp(whatsapp):
            errores.append("WhatsApp inválido")
        
        if email and not Validadores.validar_email(email):
            errores.append("Email inválido")
        
        return len(errores) == 0, errores
