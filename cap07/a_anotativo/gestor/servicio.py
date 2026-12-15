from .modelo import Tarea
# #if Correo
from .notificaciones import avisar_correo
# #endif
# #if Telegram
from .notificaciones import avisar_telegram
# #endif


class ServicioTareas:
    def __init__(self, repo):
        self.repo = repo

    def crear(self, titulo):
        tarea = Tarea(self.repo.siguiente_id(), titulo)
        self.repo.guardar(tarea)
        # #if Correo
        avisar_correo(f"Nueva tarea {tarea.id}. {titulo}")
        # #endif
        # #if Telegram
        avisar_telegram(f"Nueva tarea {tarea.id}. {titulo}")
        # #endif
        return tarea

    def completar(self, id):
        tarea = self._buscar(id)
        tarea.hecha = True
        self.repo.guardar(tarea)
        # #if Correo
        avisar_correo(f"Tarea {id} completada")
        # #endif
        # #if Telegram
        avisar_telegram(f"Tarea {id} completada")
        # #endif
        return tarea

    def borrar(self, id):
        tarea = self._buscar(id)
        self.repo.borrar(id)
        return tarea

    def listar(self):
        return self.repo.todas()

    def _buscar(self, id):
        for tarea in self.repo.todas():
            if tarea.id == id:
                return tarea
        raise KeyError(id)
