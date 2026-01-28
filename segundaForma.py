def login():
    nombre_usuario = input('Ingresa tu nombre de usuario: ')
    if nombre_usuario == 'admin':
        print('Usuario correcto')
        for i in range(3):
            clave = input(f'Ingresa tu clave: (intento n° {i + 1}): ')
            if clave == '123456':
                print('Acceso concedido')
                break
            else:
                print('Contraseña incorrecta')
            if i == 2:
                print('Contraseña bloqueda')
    else:
        print('Usuario no existente')

login()