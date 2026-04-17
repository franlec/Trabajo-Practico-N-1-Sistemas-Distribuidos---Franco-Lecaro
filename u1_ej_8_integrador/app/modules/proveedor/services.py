from typing import List, Optional
from .schemas import ProveedorCreate, ProveedorRead

# Simulamos algunos registros iniciales
db_proveedores: List[ProveedorRead] = [
    ProveedorRead(id=1, nombre="Tech Supplies", email="ventas@techsupplies.com", telefono="1122334455", activo=True),
    ProveedorRead(id=2, nombre="Office Solutions", email="contacto@officesolutions.com", telefono="5544332211", activo=True),
]
id_counter = 3


def crear(data: ProveedorCreate) -> ProveedorRead:
    global id_counter
    nueva = ProveedorRead(id=id_counter, **data.model_dump())
    db_proveedores.append(nueva)
    id_counter += 1
    return nueva


def obtener_todos(skip: int = 0, limit: int = 10, nombre: Optional[str] = None) -> List[ProveedorRead]:
    resultado = db_proveedores
    if nombre:
        resultado = [p for p in resultado if nombre.lower() in p.nombre.lower()]
    return resultado[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ProveedorRead]:
    for p in db_proveedores:
        if p.id == id:
            return p
    return None


def actualizar_total(id: int, data: ProveedorCreate) -> Optional[ProveedorRead]:
    for index, p in enumerate(db_proveedores):
        if p.id == id:
            actualizada = ProveedorRead(id=id, **data.model_dump())
            db_proveedores[index] = actualizada
            return actualizada
    return None


def desactivar(id: int) -> Optional[ProveedorRead]:
    for index, p in enumerate(db_proveedores):
        if p.id == id:
            p_dict = p.model_dump()
            p_dict["activo"] = False
            actualizada = ProveedorRead(**p_dict)
            db_proveedores[index] = actualizada
            return actualizada
    return None
