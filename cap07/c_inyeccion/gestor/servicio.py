from .modelo import Tarea


class ServicioTareas:
    def __init__(self, repo, notificadores=()):
        self.repo = repo
        self.notificadores = list(notificadores)

    def crear(self, titulo):
        tarea = Tarea(self.repo.siguiente_id(), titulo)
        self.repo.guardar(tarea)
        self._avisar(f"Nueva tarea {tarea.id}. {titulo}")
        return tarea

    def completar(self, id):
        tarea = self._buscar(id)
        tarea.hecha = True
        self.repo.guardar(tarea)
        self._avisar(f"Tarea {id} completada")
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

    def _avisar(self, texto):
        for notificador in self.notificadores:
            notificador.enviar(texto)
