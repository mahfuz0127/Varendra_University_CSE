<?php
session_start();
require "connect.php";

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit();
}

$id = isset($_GET['id']) ? (int)$_GET['id'] : (int)($_POST['id'] ?? 0);

// Load the student
$stmt = mysqli_prepare($conn, "SELECT * FROM student WHERE id = ?");
mysqli_stmt_bind_param($stmt, "i", $id);
mysqli_stmt_execute($stmt);
$student = mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));

if (!$student) {
    die("Student not found.");
}

$name_error = $semester_error = $section_error = "";

if (isset($_POST['update'])) {
    $student_name = trim($_POST['student_name']);
    $semester     = trim($_POST['semester']);
    $section      = trim($_POST['section']);
    $password     = $_POST['password']; // optional

    if ($student_name === "") $name_error = "* Input student name";
    if ($semester === "")     $semester_error = "* Input semester";
    if ($section === "")      $section_error = "* Input section";

    if ($name_error . $semester_error . $section_error === "") {
        $stmt = mysqli_prepare($conn, "UPDATE student SET student_name=?, semester=?, section=? WHERE id=?");
        mysqli_stmt_bind_param($stmt, "sssi", $student_name, $semester, $section, $id);
        mysqli_stmt_execute($stmt);

        // Change password only if a new one was typed
        if ($password !== "") {
            $hash = password_hash($password, PASSWORD_DEFAULT);
            $stmt = mysqli_prepare($conn, "UPDATE user SET password=? WHERE student_id=?");
            mysqli_stmt_bind_param($stmt, "ss", $hash, $student['student_id']);
            mysqli_stmt_execute($stmt);
        }

        header("Location: student_info.php");
        exit();
    }

    // keep typed values if there was an error
    $student['student_name'] = $student_name;
    $student['semester'] = $semester;
    $student['section'] = $section;
}
?>
<!DOCTYPE html>
<html>
<head><title>Update Student</title></head>
<body>
<h2>Update Student</h2>

<form method="post" action="">
    <input type="hidden" name="id" value="<?php echo $id; ?>">

    Student ID: <b><?php echo htmlspecialchars($student['student_id']); ?></b><br><br>

    Student Name: <input type="text" name="student_name" value="<?php echo htmlspecialchars($student['student_name']); ?>">
    <span style="color:red"><?php echo $name_error; ?></span><br><br>

    Semester: <input type="text" name="semester" value="<?php echo htmlspecialchars($student['semester']); ?>">
    <span style="color:red"><?php echo $semester_error; ?></span><br><br>

    Section: <input type="text" name="section" value="<?php echo htmlspecialchars($student['section']); ?>">
    <span style="color:red"><?php echo $section_error; ?></span><br><br>

    New Password: <input type="password" name="password"> (leave empty to keep old)<br><br>

    <input type="submit" name="update" value="Update">
    <a href="student_info.php">Cancel</a>
</form>
</body>
</html>
