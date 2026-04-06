class NetworkDevice:
    def __init__(self,name,ip_address,device_type):
        self.name = name
        self.ip_address = ip_address
        self.device_type = device_type

    def showInfo(self):
        print(f"Dispositivo: {self.name} | IP: {self.ip_address} | Tipo: {self.device_type}")
    
    def pingTest(self):
        print(f"Realizando ping al dispositivo {self.name}")

dev1 = NetworkDevice("Router1","10.0.0.1","Router")
dev2 = NetworkDevice("Switch","10.0.0.2","Switch")
dev3 = NetworkDevice("Firewall","10.0.0.3","Firewall")

dev1.showInfo()
dev2.showInfo()
dev3.showInfo()

dev1.pingTest()
dev2.pingTest()
dev3.pingTest()