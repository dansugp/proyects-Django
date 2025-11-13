from biblioteca.models import Autor, Libro, Resena

    # Crear autores
autor1 = Autor.objects.create(nombre="Gabriel García Márquez", nacionalidad="Colombiana")
autor2 = Autor.objects.create(nombre="Isabel Allende", nacionalidad="Chilena")
autor3 = Autor.objects.create(nombre="Mario Vargas Llosa", nacionalidad="Peruana")
autor4 = Autor.objects.create(nombre="Jorge Luis Borges", nacionalidad="Argentina")

    # Crear libros
libro1 = Libro.objects.create(
        titulo="Cien Años de Soledad",
        autor=autor1,
        fecha_publicacion="1967-05-30",
        resumen="Una novela que narra la historia de la familia Buendía en el pueblo ficticio de Macondo."
    )
libro2 = Libro.objects.create(
        titulo="La Casa de los Espíritus",
        autor=autor2,
        fecha_publicacion="1982-01-01",
        resumen="Una saga familiar que mezcla lo real con lo sobrenatural en el contexto de la historia chilena."
    )
libro3 = Libro.objects.create(
        titulo="La Ciudad y los Perros",
        autor=autor3,
        fecha_publicacion="1963-10-01",
        resumen="Una crítica a la sociedad peruana a través de la vida en un colegio militar."
    )
libro4 = Libro.objects.create(
        titulo="Ficciones",
        autor=autor4,
        fecha_publicacion="1944-01-01",
        resumen="Una colección de cuentos que exploran temas como la realidad, el infinito y los laberintos."
    )

    # Crear reseñas
resena1 = Resena.objects.create(
        libro=libro1,
        texto="Una obra maestra de la literatura latinoamericana que captura la esencia del realismo mágico.",
        calificacion=5 )
resena2 = Resena.objects.create(
        libro=libro2,
        texto="Una novela fascinante que combina historia, política y elementos sobrenaturales de manera magistral.",
        calificacion=4 )
resena3 = Resena.objects.create(
        libro=libro3,
        texto="Una crítica profunda y conmovedora sobre la rigidez y la violencia en las instituciones.",
        calificacion=4 )
resena4 = Resena.objects.create(
        libro=libro4,
        texto="Una colección de cuentos que desafían la percepción de la realidad y la lógica.",
        calificacion=5 )