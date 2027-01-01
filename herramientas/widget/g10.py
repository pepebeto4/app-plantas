_g9=open('/home/claude/cuenta/g9.py').read();exec(_g9[:_g9.index('\nT9=[')])
MP=[
('Dragon','El dragón','dragon',Z((5,'Guardo un tesoro:<br>mi maceta.',60),(7,'Dragón pequeño.<br>Mal genio grande.',-60),(3,'Escupo humo.<br>Por falta de agua.',0),(4,'Vuelo bajo.<br>Bebo despacio.',110),(12,'Mil años.<br>Ni una queja.',-110),(6,'Mucho plumaje.<br>Poco fuego.',160)),('#3E1E5A','#FFD0A0')),
('Caballero','El caballero','caballero',Z((5,'Armadura, sí.<br>Chubasquero, no.',-60),(8,'Escudero<br>en prácticas.',60),(4,'Me entra aire<br>por la visera.',150),(3,'Juré no beber<br>hasta el jueves.',-110),(14,'Resisto<br>el asedio.',100),(6,'Mi reino<br>por un vaso.',0)),()),
('Piedra','La regadera en la roca','piedra',Z((1,'Solo el digno<br>la levantará.',0),(2,'Tira fuerte.<br>Yo miro.',60),(1,'Lleva ahí siglos.<br>Como mi sed.',-60),(2,'El elegido<br>viene con agua.',110),(2,'No hay prisa.<br>Hay leyenda.',-110),(1,'Rey, no sé.<br>Regador, sí.',170)),('#0E3E32',)),
('Torre','La torre del cuento','torre',Z((4,'Trepa si quieres.<br>Pero con agua.',0),(7,'Érase una vez<br>un grifo.',60),(5,'Me han crecido<br>las puntas.',-60),(3,'Castillo propio.<br>Sin fontanero.',140),(10,'Aquí arriba<br>no molesta nadie.',-120),(6,'Vistas bonitas.<br>Cubo, ninguno.',-160)),()),
('Caldero','El caldero','caldero',Z((1,'Una pizca de sal.<br>No: de agua.',-60),(2,'Hechizo corto.<br>Sed larga.',60),(1,'Burbujea.<br>Yo no lo bebo.',110),(2,'Poción secreta:<br>agua del grifo.',0),(2,'Ojo de sapo, no.<br>Agua, sí.',-110),(1,'Abracadabra.<br>Regadera.',160)),()),
('Calabaza','La calabaza','calabaza',Z((2,'Dulces no.<br>Agua.',60),(1,'Susto pequeño.<br>Sed grande.',-60),(1,'Truco o riego.',0),(2,'Lo que da miedo<br>es tu regadera.',-110),(2,'Esta cara<br>es de sed.',110),(1,'Vengo disfrazada<br>de sedienta.',170)),('#2A1246',)),
('Villano','La planta supervillana','villano',Z((4,'Conquistaré<br>el salón.',-50),(6,'Pequeño.<br>Pero malvado.',60),(3,'Mi plan tiene<br>agujeros.',110),(5,'De la paz,<br>nada.',-110),(7,'Mi plan malvado:<br>no necesitarte.',0),(4,'Risa malvada.<br>Tos seca.',150)),()),
('Heroe','La planta superheroína','heroe',Z((1,'Mi poder:<br>crecer.',60),(2,'Salvo el mundo.<br>Después del riego.',0),(1,'Capa nueva.<br>Agujeros de serie.',-50),(2,'Al rescate.<br>Trae agua.',110),(2,'Visión de rayos.<br>Boca seca.',-110),(1,'¿Es un pájaro?<br>Es una areca.',170)),('#C2583A','#A8442E','#D0683E','#FFF0B8')),
('Pirata','La planta pirata','pirata',Z((5,'Agua por todas<br>partes. Salada.',60),(7,'Grumete.<br>Con maceta.',-50),(3,'Mapa antiguo.<br>Con agujeros.',140),(4,'Bandera blanca.<br>De momento.',-110),(11,'Travesía larga.<br>Sin quejas.',100),(6,'El tesoro<br>era un grifo.',0)),()),
('Cohete','El cohete','cohete',Z((4,'Rumbo a Marte.<br>Hay hielo.',-50),(7,'Un asiento.<br>Me sobra.',60),(5,'Otro planeta.<br>Tampoco hay agua.',0),(3,'Venimos en paz.<br>Y con sed.',110),(13,'Nos vemos<br>en dos lunas.',-110),(6,'Despegue.<br>Con melena.',160)),('#7A2A8E','#5A1A6E')),
('Robot','El robot','robot',Z((-1,'Error 404:<br>agua no encontrada.',0),(-2,'Batería baja.<br>Y maceta seca.',60),(-3,'Me faltan piezas.<br>Y agua.',-50),(-4,'Reinicia.<br>Con regadera.',140),(-9,'Modo ahorro<br>desde hace días.',-110),(-2,'Actualización<br>pendiente: riego.',180)),()),
('Laboratorio','El laboratorio','laboratorio',Z((-2,'Experimento:<br>vivir sin agua.',60),(-1,'Muestra pequeña.<br>Resultado seco.',-50),(-4,'¡Está viva!<br>De milagro.',110),(-3,'¡Vive!<br>Por poco.',0),(-15,'Sujeto 6:<br>no se inmuta.',-90),(-5,'Hipótesis:<br>te has olvidado.',160)),('#16344A',)),
]
def main():
    os.makedirs('project11',exist_ok=True)
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for m in MP:
        try: s,h=bd(m[0],m[1],multi(*m[2:],src=_g9))
        except Exception as e: print('FALLA',m[0],repr(e));continue
        open(f'k_{m[0]}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'k_{m[0]}.h','w').write(str(h));open(f'project11/{m[0]}.dc.html','w').write(s);print(m[0],len(s))
if __name__=='__main__': main()
