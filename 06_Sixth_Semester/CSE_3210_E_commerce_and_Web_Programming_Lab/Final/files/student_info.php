<?php
session_start();
require "connect.php";

// Only logged-in users can see this page
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit();
}

$student_id = $student_name = $semester = $section = "";
$id_error = $name_error = $semester_error = $section_error = $password_error = "";
$message = "";

if (isset($_POST['submit'])) {
    $student_id   = trim($_POST['student_id']);
    $student_name = trim($_POST['student_name']);
    $semester     = trim($_POST['semester']);
    $section      = trim($_POST['section']);
    $password     = $_POST['password'];

    if ($student_id === "")   $id_error = "* Input student ID";
    if ($student_name === "") $name_error = "* Input student name";
    if ($semester === "")     $semester_error = "* Input semester";
    if ($section === "")      $section_error = "* Input section";
    if ($password === "")     $password_error = "* Input password";

    if ($id_error . $name_error . $semester_error . $section_error . $password_error === "") {
        // Does this ID already exist?
        $stmt = mysqli_prepare($conn, "SELECT id FROM student WHERE student_id = ?");
        mysqli_stmt_bind_param($stmt, "s", $student_id);  //
        mysqli_stmt_execute($stmt);
        mysqli_stmt_store_result($stmt);

        if (mysqli_stmt_num_rows($stmt) > 0) {
            $message = "This ID already exists.";
        } else {
            $stmt = mysqli_prepare($conn, "INSERT INTO student (student_id, student_name, semester, section) VALUES (?, ?, ?, ?)");
            mysqli_stmt_bind_param($stmt, "ssss", $student_id, $student_name, $semester, $section);

            if (mysqli_stmt_execute($stmt)) {
                $hash = password_hash($password, PASSWORD_DEFAULT);
                $stmt = mysqli_prepare($conn, "INSERT INTO user (student_id, password) VALUES (?, ?)");
                mysqli_stmt_bind_param($stmt, "ss", $student_id, $hash);
                mysqli_stmt_execute($stmt);

                $message = "Record inserted successfully!";
                $student_id = $student_name = $semester = $section = ""; // clear the form
            } else {
                $message = "Insertion failed: " . mysqli_error($conn);
            }
        }
    }
}
?>
<!DOCTYPE html>
<html>
<head><title>Student Info</title></head>
<body>

<p>Logged in as: <b><?php echo htmlspecialchars($_SESSION['user_id']); ?></b></p>
<p style="color:green"><?php echo htmlspecialchars($message); ?></p>

<form method="post" action="">
    Student ID: <input type="text" name="student_id" value="<?php echo htmlspecialchars($student_id); ?>">
    <span style="color:red"><?php echo $id_error; ?></span><br><br>

    Student Name: <input type="text" name="student_name" value="<?php echo htmlspecialchars($student_name); ?>">
    <span style="color:red"><?php echo $name_error; ?></span><br><br>

    Semester: <input type="text" name="semester" value="<?php echo htmlspecialchars($semester); ?>">
    <span style="color:red"><?php echo $semester_error; ?></span><br><br>

    Section: <input type="text" name="section" value="<?php echo htmlspecialchars($section); ?>">
    <span style="color:red"><?php echo $section_error; ?></span><br><br>

    Password: <input type="password" name="password">
    <span style="color:red"><?php echo $password_error; ?></span><br><br>

    <input type="submit" name="submit" value="Insert">
</form>

<br>

<table border="1" cellpadding="5">
    <tr>
        <th>Student ID</th><th>Student Name</th><th>Semester</th><th>Section</th><th>Action</th>
    </tr>
    <?php
    $execute = mysqli_query($conn, "SELECT * FROM student");
    while ($row = mysqli_fetch_assoc($execute)) {
    ?>
    <tr>
        <td><?php echo htmlspecialchars($row['student_id']); ?></td>
        <td><?php echo htmlspecialchars($row['student_name']); ?></td>
        <td><?php echo htmlspecialchars($row['semester']); ?></td>
        <td><?php echo htmlspecialchars($row['section']); ?></td>
        <td>
            <a href="update.php?id=<?php echo $row['id']; ?>">Update</a>
            <form method="post" action="delete.php" style="display:inline"
                  onsubmit="return confirm('Delete this student?');">
                <input type="hidden" name="id" value="<?php echo $row['id']; ?>">
                <input type="submit" value="Delete">
            </form>
        </td>
    </tr>
    <?php } ?>
</table>

<br><br>
<a href="logout.php">Logout</a>

</body>
</html>
