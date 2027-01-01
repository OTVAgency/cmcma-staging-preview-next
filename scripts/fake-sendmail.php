#!/usr/bin/env php
<?php
$target = getenv('MAIL_CAPTURE_FILE') ?: (__DIR__ . '/../.tmp-mail-capture.txt');
$payload = stream_get_contents(STDIN);
file_put_contents($target, $payload . "\n---\n", FILE_APPEND);