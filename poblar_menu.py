import os
import django

# Configurar el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mcd_fastorder_backend.settings')
django.setup()

from mcd_v1.models import Producto, Cliente

def poblar():
    print("Poblando base de datos de McD-FastOrder...")

    # 0. Limpiar registros anteriores con IDs antiguos o vacíos (si existen)
    eliminados, _ = Producto.objects.filter(
        idProducto__in=["", "PROD-001", "PROD-002", "PROD-003", "PROD-004", "PROD-005"]
    ).delete()
    if eliminados:
        print(f"🧹 {eliminados} registro(s) anterior(es) eliminado(s).")

    # 1. Insertar Productos Base con los IDs ("1" al "5") que espera la interfaz
    productos = [
        {"id": "1", "nombre": "Big Mac", "precio": 4990},
        {"id": "2", "nombre": "Cuarto de Libra con Queso", "precio": 5290},
        {"id": "3", "nombre": "McNuggets 10 pzs", "precio": 3990},
        {"id": "4", "nombre": "Papas Fritas Medianas", "precio": 1890},
        {"id": "5", "nombre": "Bebida Mediana", "precio": 1500},
    ]

    for p in productos:
        obj, created = Producto.objects.update_or_create(
            idProducto=p["id"],
            defaults={
                "nombreProducto": p["nombre"],
                "precioBase": p["precio"],
                "disponibleStock": True,
            }
        )
        estado = "creado" if created else "actualizado"
        print(f"✔️ Producto {estado}: ID {p['id']} - {p['nombre']}")

    # 2. Insertar Cliente de Prueba (necesario para /cliente/1/ y el carrito express)
    cliente, created = Cliente.objects.update_or_create(
        idCliente="1",
        defaults={
            "tokenDispositivo": "token_felipe_celular",
            "preferenciaId": "1",
        }
    )
    estado_cli = "creado" if created else "actualizado"
    print(f"✔️ Cliente de prueba ID: 1 {estado_cli} con éxito.")

    print("¡Proceso de poblamiento finalizado con éxito!")

if __name__ == '__main__':
    poblar()