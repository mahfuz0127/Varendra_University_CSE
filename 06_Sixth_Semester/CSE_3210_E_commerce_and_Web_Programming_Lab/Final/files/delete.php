<?php
session_start();
require "connect.php";

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit();
}

// Only accept POST (a link can be triggered by accident or by bots)
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['id'])) {
    $id = (int)$_POST['id'];

    // Find the student_id so we can delete the login row too
    $stmt = mysqli_prepare($conn, "SELECT student_id FROM student WHERE id = ?");
    mysqli_stmt_bind_param($stmt, "i", $id);
    mysqli_stmt_execute($stmt);
    $row = mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));

    if ($row) {
        $stmt = mysqli_prepare($conn, "DELETE FROM user WHERE student_id = ?");
        mysqli_stmt_bind_param($stmt, "s", $row['student_id']);
        mysqli_stmt_execute($stmt);

        $stmt = mysqli_prepare($conn, "DELETE FROM student WHERE id = ?");
        mysqli_stmt_bind_param($stmt, "i", $id);
        mysqli_stmt_execute($stmt);
    }
}

header("Location: student_info.php");
exit();
