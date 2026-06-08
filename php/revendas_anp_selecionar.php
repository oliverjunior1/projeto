<?php

$config = parse_ini_file('../config/config.ini', true);

$db = $config['database'];

$server = $db['server'];
$database = $db['database'];
$username = $db['username'];
$password = $db['password'];
$table = $db['table'];
$schema = $db['schema'];

$conn = new PDO(
    "sqlsrv:Server=$server;Database=$database",
    $username,
    $password
);

$sql = "
SELECT
    cnpj,
    razao_social,
    uf,
    municipio,
    autorizacao,
    data_publicacao
FROM $schema.$table
";

$stmt = $conn->query($sql);

$dados = $stmt->fetchAll(PDO::FETCH_ASSOC);

header('Content-Type: application/json');

echo json_encode([
    "data" => $dados
]);

?>