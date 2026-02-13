import base64
from abc import ABC, abstractmethod

class GadgetChain(ABC):
    def __init__(self, command=None):
        self.command = command
    
    @abstractmethod
    def generate(self):
        pass
    
    @property
    @abstractmethod
    def name(self):
        pass
    
    @property
    @abstractmethod
    def version(self):
        pass
    
    @property
    @abstractmethod
    def type(self):
        pass
    
    def build(self, encode=True, encoding='base64'):
        payload = self.generate()
        if encode and encoding == 'base64':
            return base64.b64encode(payload)
        return payload

class PHPObject:
    def __init__(self, class_name, properties=None):
        self.class_name = class_name
        self.properties = properties or {}
    
    def add_property(self, name, value, visibility='public'):
        self.properties[name] = value
        return self
    
    def serialize(self):
        props = ''.join([
            f's:{len(k)}:"{k}";s:{len(str(v))}:"{v}";'
            for k, v in self.properties.items()
        ])
        return f'O:{len(self.class_name)}:"{self.class_name}":{len(self.properties)}:{{{props}}}'
