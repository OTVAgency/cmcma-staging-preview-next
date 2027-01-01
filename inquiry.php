<?php
declare(strict_types=1);

require __DIR__ . '/config/mail.php';

const FROM_ADDRESS = 'no-reply@cmcma.org';

function wants_json(): bool
{
    if (!empty($_POST['ajax']) || !empty($_GET['ajax'])) {
        return true;
    }
    $accept = $_SERVER['HTTP_ACCEPT'] ?? '';
    return str_contains($accept, 'application/json');
}

function respond(int $status, array $payload): void
{
    if (wants_json()) {
        http_response_code($status);
        header('Content-Type: application/json; charset=UTF-8');
        echo json_encode($payload, JSON_UNESCAPED_UNICODE);
        exit;
    }
    $redirect = $payload['redirect'] ?? 'index.html';
    if ($status >= 400) {
        $separator = str_contains($redirect, '?') ? '&' : '?';
        $redirect .= $separator . 'form_error=1';
    } else {
        $separator = str_contains($redirect, '?') ? '&' : '?';
        $redirect .= $separator . 'thanks=1';
    }
    header('Location: ' . $redirect, true, 303);
    exit;
}

function strip_header_chars(string $value): string
{
    return str_replace(["\r", "\n", "\0"], '', trim($value));
}

function valid_email(string $email): bool
{
    return $email !== '' && filter_var($email, FILTER_VALIDATE_EMAIL) !== false;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    respond(405, ['ok' => false, 'error' => 'Method not allowed', 'redirect' => 'index.html']);
}

$honeypot = strip_header_chars((string) ($_POST['website'] ?? ''));
if ($honeypot !== '') {
    $return = strip_header_chars((string) ($_POST['return_url'] ?? 'index.html'));
    respond(200, ['ok' => true, 'redirect' => $return ?: 'index.html']);
}

$formName = strip_header_chars((string) ($_POST['form_name'] ?? 'Website inquiry'));
$name = strip_header_chars((string) ($_POST['name'] ?? ''));
$email = strip_header_chars((string) ($_POST['email'] ?? ''));
$message = trim((string) ($_POST['message'] ?? ''));
$returnUrl = strip_header_chars((string) ($_POST['return_url'] ?? 'index.html'));
if ($returnUrl === '' || str_contains($returnUrl, '://') || str_starts_with($returnUrl, '//')) {
    $returnUrl = 'index.html';
}

$errors = [];
if ($name === '') {
    $errors[] = 'Name is required.';
}
if (!valid_email($email)) {
    $errors[] = 'A valid email is required.';
}

$bodyLines = ["Form: {$formName}", "Name: {$name}", "Email: {$email}", ''];

$kind = strtolower(strip_header_chars((string) ($_POST['form_kind'] ?? '')));

if ($kind === 'contact') {
    $inquiryType = strip_header_chars((string) ($_POST['inquiry_type'] ?? ''));
    if ($message === '') {
        $errors[] = 'Message is required.';
    }
    $bodyLines[] = "Inquiry type: {$inquiryType}";
    $bodyLines[] = '';
    $bodyLines[] = $message;
} elseif ($kind === 'involved') {
    $phone = strip_header_chars((string) ($_POST['phone'] ?? ''));
    $interest = strip_header_chars((string) ($_POST['interest'] ?? ''));
    if ($interest === '') {
        $errors[] = 'Please choose an interest.';
    }
    if ($message === '') {
        $errors[] = 'Message is required.';
    }
    if ($phone !== '') {
        $bodyLines[] = "Phone: {$phone}";
    }
    $bodyLines[] = "Interest: {$interest}";
    $bodyLines[] = '';
    $bodyLines[] = $message;
} elseif ($kind === 'newsletter') {
    $consent = $_POST['consent'] ?? null;
    if ($consent === null || $consent === '') {
        $errors[] = 'Consent is required.';
    }
    $bodyLines[] = 'Newsletter interest signup.';
    $bodyLines[] = 'Consent: yes';
} else {
    $errors[] = 'Unknown form type.';
}

if ($errors) {
    respond(400, ['ok' => false, 'errors' => $errors, 'redirect' => $returnUrl]);
}

$subject = "[CMCMA] {$formName}";
$body = implode("\n", $bodyLines);
$encodedSubject = '=?UTF-8?B?' . base64_encode($subject) . '?=';

$headers = [
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'From: ' . FROM_ADDRESS,
    'Reply-To: ' . $email,
];

$sent = @mail(CMCMA_RECIPIENT, $encodedSubject, $body, implode("\r\n", $headers));
if (!$sent) {
    respond(500, ['ok' => false, 'error' => 'Mail could not be sent.', 'redirect' => $returnUrl]);
}

respond(200, ['ok' => true, 'redirect' => $returnUrl]);