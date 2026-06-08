<!DOCTYPE html>
<html lang="pt-br">
<head>

<meta charset="utf-8">

<link rel="stylesheet"
href="https://cdn.datatables.net/1.13.8/css/jquery.dataTables.min.css">

<script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>

<script src="https://cdn.datatables.net/1.13.8/js/jquery.dataTables.min.js"></script>

<title>Revendas ANP</title>

</head>

<body>

<h2>Revendas GLP ANP</h2>

<table id="tabela" class="display" style="width:100%">

<thead>
<tr>
    <th>CNPJ</th>
    <th>Razão Social</th>
    <th>UF</th>
    <th>Município</th>
    <th>Autorização</th>
    <th>Data Publicação</th>
</tr>
</thead>

</table>

<script>

$(document).ready(function(){

    $('#tabela').DataTable({

        ajax: {
            url: 'revendas_anp_selecionar.php',
            dataSrc: 'data'
        },

        columns: [
            { data: 'cnpj' },
            { data: 'razao_social' },
            { data: 'uf' },
            { data: 'municipio' },
            { data: 'autorizacao' },
            { data: 'data_publicacao' }
        ]
    });

});

</script>

</body>
</html>