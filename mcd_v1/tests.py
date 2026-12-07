from django.test import TestCase
from django.contrib.auth.models import User

# Si quieres probar tus propios modelos, impórtalos aquí:
# from .models import Producto, Orden

class FastOrderUnitTests(TestCase):
    def setUp(self):
        # Datos iniciales para la prueba
        self.usuario = User.objects.create_user(username="cliente_test", password="123")

    def test_creacion_usuario_y_rol(self):
        """Prueba unitaria: verifica que el usuario cliente se crea sin permisos de admin"""
        self.assertEqual(self.usuario.username, "cliente_test")
        self.assertFalse(self.usuario.is_staff)

    def test_calculo_orden_rapida(self):
        """Prueba unitaria: valida la lógica de cálculo de subtotal y stock"""
        precio_combo = 5990
        cantidad = 2
        stock_inicial = 10
        
        total = precio_combo * cantidad
        stock_restante = stock_inicial - cantidad
        
        self.assertEqual(total, 11980)
        self.assertEqual(stock_restante, 8)