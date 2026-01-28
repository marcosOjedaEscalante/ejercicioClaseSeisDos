def login():
    for i in range(3):
        nombre_usuario = input('Ingresa tu nombrede usuario: ')
        clave = input(f'Ingresa tu clave (intento n° {i + 1}): ')
        if nombre_usuario == 'admin' and clave == '123456':
            print('Acceso concedido')
            break
        else:
            print('Acceso denegado, datos ingresados no válidos')
    print('Se acabaron los intentos de ingreso de contraseña, se bloqueará, contacta a tu banco')
    
login()