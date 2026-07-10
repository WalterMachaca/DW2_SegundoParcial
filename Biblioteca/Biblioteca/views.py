
from django.http import HttpResponse

def inicio(request):
    html = """
```html
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Biblioteca Nacional de Sucre</title>

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<style>

body{
    font-family: Arial, Helvetica, sans-serif;
    background:#f5f7fa;
}

header{
    background:#009929;
    color:white;
    text-align:center;
    padding:40px;
}

section{
    padding:40px 20px;
}

h2{
    color:#009929;
    margin-bottom:20px;
}

.card{
    transition:0.3s;
    background:#009929;
    color:white;
}

.card:hover{
    transform:scale(1.03);
}

table{
    background:white;
}

footer{
    background:#212529;
    color:white;
    text-align:center;
    padding:20px;
}

</style>

</head>

<body>

<!-- Encabezado -->

<header>

<h1>Biblioteca Nacional de Sucre</h1>

<p>Bienvenido a nuestra biblioteca virtual</p>

</header>

<div class="container">

<!-- Sobre Nosotros -->

<section>

<h2>Sobre Nosotros</h2>

<p>
Somos una biblioteca nacional dedicada a la promoción y difusión del conocimiento,
ofreciendo un amplio conjunto de recursos y servicios para estudiantes, investigadores
y todos los interesados en el acceso a la información.
</p>

</section>

<!-- Servicios -->

<section>

<h2>Servicios</h2>

<div class="row">

<div class="col-md-3">
<div class="card p-3">
<h5>Préstamo de libros</h5>
<p>Acceso a una amplia colección de libros para préstamo.</p>
</div>
</div>

<div class="col-md-3">
<div class="card p-3">
<h5>Sala de lectura</h5>
<p>Un espacio dedicado a la lectura y el estudio.</p>
</div>
</div>

<div class="col-md-3">
<div class="card p-3">
<h5>Consulta de archivos históricos</h5>
<p>Acceso a documentos y materiales de interés histórico.</p>
</div>
</div>

<div class="col-md-3">
<div class="card p-3">
<h5>Acceso a recursos digitales</h5>
<p>Acceso a bases de datos, revistas electrónicas y otros recursos digitales.</p>
</div>
</div>

</div>

</section>

<!-- Horarios de atención -->

<section>

<h2>Horarios de atención</h2>

<table class="table table-bordered table-striped">

<thead class="table-success">

<tr>

<th>Servicio</th>

<th>Días</th>

<th>Horario</th>

</tr>

</thead>

<tbody>

<tr>

<td>Préstamo de libros</td>

<td>Lunes a Viernes</td>

<td>8:00 - 18:00</td>

</tr>

<tr>

<td>Prestación de servicios</td>

<td>Martes y Jueves</td>

<td>8:00 - 18:00</td>

</tr>

<tr>

<td>Acceso a recursos digitales</td>

<td>Lunes a Sábados</td>

<td>08:00 - 18:00</td>

</tr>

<tr>

<td>Consulta de archivos históricos</td>

<td>Viernes</td>

<td>14:00 - 18:00</td>

</tr>

</tbody>

</table>

</section>

<!-- Contacto -->

<section>

<h2>Contacto</h2>

<p><strong>Dirección:</strong> Av. Hernando Siles Nº 123</p>

<p><strong>Teléfono:</strong> +591 71234567</p>

<p><strong>Correo:</strong> contacto@BibliotecaNacionalSucre.com</p>

</section>

</div>

<!-- Pie de página -->

<footer>

© 2026 Biblioteca Nacional de Sucre. Todos los derechos reservados.

</footer>

</body>

</html>
```

    """

    return HttpResponse(html)