<?php
// save this as hash_password.php in your project root
$password = "password123"; // Change this to whatever password you want
$hashed = password_hash($password, PASSWORD_BCRYPT);
echo "Hashed password: " . $hashed;
?>

// Student 1
App\Models\User::create([
    'student_id' => 'STU019',
    'email' => 'george.wilson@usiu.ac.ke',
    'password' => bcrypt('password123'),
    'role' => 'student',
    'full_name' => 'George Wilson',
    'phone' => '0712345678'
]);

// Student 2
App\Models\User::create([
    'student_id' => 'STU020',
    'email' => 'kyle.johnson@usiu.ac.ke',
    'password' => bcrypt('password123'),
    'role' => 'student',
    'full_name' => 'Kyle Johnson',
    'phone' => '0723456789'
]);

// Admin user
App\Models\User::create([
    'student_id' => null,
    'email' => 'peter.admin@usiu.ac.ke',
    'password' => bcrypt('admin123'),
    'role' => 'admin',
    'full_name' => 'Peter Admin',
    'phone' => '0700000000'
]);