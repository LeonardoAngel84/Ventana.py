import tkinter as tk

ventana = tk.Tk()
ventana.title("Mi Primera App")  # Esto pone título a la barra superior
ventana.geometry("400x200")

# Crear el componente de texto (Label)
# El primer parámetro es dónde queremos ponerlo (ventana)
etiqueta = tk.Label(ventana, text="¡Hola Mundo, estoy usando Python 🐍​!", font=("Arial", 15))

# Empaquetamos el texto para que se muestre
# Si no usas .pack(), el objeto existe pero no se "dibuja" en la interfaz
etiqueta.pack(pady=50) # 'pady' agrega un poco de espacio arriba y abajo

# Crear el botón
btn_salir = tk.Button(ventana,text="Salir", command=ventana.destroy, fg="white", bg='#d63031', font=("Arial", 12))
btn_salir.pack(pady=20, expand=True)

# Iniciar el bucle de eventos
ventana.mainloop()
