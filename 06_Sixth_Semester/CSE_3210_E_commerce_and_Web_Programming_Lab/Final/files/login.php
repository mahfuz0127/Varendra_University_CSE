<?php
session_start();
require "connect.php";

// Already logged in? Go to info page.
if (isset($_SESSION['user_id'])) {
    header("Location: student_info.php");
    exit();
}

$uname = "";
$uname_error = $upass_error = $login_error = "";

if (isset($_POST['login'])) {
    $uname = trim($_POST['username']);
    $upass = $_POST['password'];

    if ($uname === "") $uname_error = "* Input student ID";
    if ($upass === "") $upass_error = "* Input password";

    if ($uname_error === "" && $upass_error === "") {
        // Get the saved hash for this student ID
        $stmt = mysqli_prepare($conn, "SELECT password FROM user WHERE student_id = ?");
        mysqli_stmt_bind_param($stmt, "s", $uname);
        mysqli_stmt_execute($stmt);
        $row = mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));

        // Compare typed password with the saved hash
        if ($row && password_verify($upass, $row['password'])) {
            session_regenerate_id(true);
            $_SESSION['user_id'] = $uname;
            header("Location: student_info.php");
            exit();
        } else {
            $login_error = "Invalid student ID or password";
        }
    }
}
?>
<!DOCTYPE html>
<html>
<head><title>Login</title></head>
<body>
    <h2>Login</h2>
    <form method="post" action="">
        Student ID: <input type="text" name="username" value="<?php echo htmlspecialchars($uname); ?>">
        <span style="color:red"><?php echo $uname_error; ?></span><br><br>

        Password: <input type="password" name="password">
        <span style="color:red"><?php echo $upass_error; ?></span><br><br>

        <span style="color:red"><?php echo $login_error; ?></span><br>

        <input type="submit" name="login" value="Login">
    </form>
</body>
</html>
