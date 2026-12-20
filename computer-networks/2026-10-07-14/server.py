from dnslib import A, QTYPE, RCODE, RR
from dnslib.server import BaseResolver, DNSServer

ZONE = "school.test."
RECORDS = {"api.lab.school.test.": "192.0.2.10", "v2.api.lab.school.test.": "192.0.2.11"}
class Resolver(BaseResolver):
    def resolve(self, request, handler):
        reply = request.reply()
        reply.header.ra = 0
        name = str(request.q.qname).lower()
        if name != ZONE and not name.endswith("." + ZONE):
            reply.header.aa = 0
            reply.header.rcode = RCODE.REFUSED
        elif name not in RECORDS:
            if not any(key.endswith("." + name) for key in RECORDS):
                reply.header.rcode = RCODE.NXDOMAIN
        elif request.q.qtype in (QTYPE.A,QTYPE.ANY):
            reply.add_answer(RR(name,QTYPE.A,ttl=60,rdata=A(RECORDS[name])))
        return reply

if __name__ == "__main__":
    udp = DNSServer(Resolver(),address="127.0.0.1",port=1053)
    tcp = DNSServer(Resolver(),address="127.0.0.1",port=1053,tcp=True)
    tcp.start_thread()
    udp.start()
