import json
import os


class Repositorio:
    """Persistência genérica em JSON para qualquer subclasse de Entidade."""

    def __init__(self, arquivo, classe):
        self.__arquivo = arquivo
        self.__classe = classe
        self.__itens = self.__ler()

    def __ler(self):
        if not os.path.exists(self.__arquivo):
            return []
        with open(self.__arquivo, encoding='utf-8') as arquivo_json:
            return [self.__classe(**dados) for dados in json.load(arquivo_json)]

    def __gravar(self):
        with open(self.__arquivo, 'w', encoding='utf-8') as arquivo_json:
            json.dump([item.to_dict() for item in self.__itens], arquivo_json, ensure_ascii=False, indent=2)

    def listar(self):
        return list(self.__itens)

    def buscar(self, id):
        return next((item for item in self.__itens if item.id == id), None)

    def proximo_id(self):
        return max((item.id for item in self.__itens), default=0) + 1

    def salvar(self, item):
        existente = self.buscar(item.id)
        if existente:
            self.__itens[self.__itens.index(existente)] = item
        else:
            self.__itens.append(item)
        self.__gravar()

    def remover(self, id):
        item = self.buscar(id)
        if item:
            self.__itens.remove(item)
            self.__gravar()
