<?php
$conn = mysqli_connect("localhost", "root", "", "practice_db");

if (!$conn) {
    die("Connection failed: " . mysqli_connect_error());
}
// Do NOT echo anything here, it would break header() redirects.
