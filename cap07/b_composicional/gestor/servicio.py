from .modelo import Tarea


class ServicioTareas:
    def __init__(self, repo):
        self.repo = repo
        self.oyentes = []

    def crear(self, titulo):
        tarea = Tarea(self.repo.siguiente_id(), titulo)
        self.repo.guardar(tarea)
        self._emitir("creada", tarea)
        return tarea

    def completar(self, id):
        tarea = self._buscar(id)
        tarea.hecha = True
        self.repo.guardar(tarea)
        self._emitir("completada", tarea)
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

    def _emitir(self, evento, tarea):
        for oyente in self.oyentes:
            oyente(evento, tarea)
