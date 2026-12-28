---
title: "Multi-Factor Authentication (MFA) "
permalink: "multi-factor-authentication-mfa"
article_id: "388498000545309406"
source: "https://help.pricelabs.co/portal/en/kb/articles/multi-factor-authentication-mfa"
category: "account/settings"
updated: "2026-06-16"
created: "2026-06-16"
---

# Multi-Factor Authentication (MFA) 

## Login Flow

1. Enter your PriceLabs email and password.
![image](https://help.pricelabs.co/galleryDocuments/edbsnca8b31d81622f5816f8e2a0f51e31677fea894ac099060720e0f745d7a9231c36d881769495291dbfb247f0b2b0d7dda?inline=true)

2. If credentials are valid, you will be prompted for OTP verification.
![image](https://help.pricelabs.co/galleryDocuments/edbsnfb51c5704b0ae46352b14621dadefc794f15dc84fd8f76c1406b50d9819423739c161f761b9d5db590a75bcf755dac94?inline=true)

3. Enter the 6-digit OTP sent to the email.
![image](https://help.pricelabs.co/galleryDocuments/edbsnc8b9a80f4ef191f379d17f22c78d67529fef41ee243e23652de4814ff86c87bc451bab551daaad2bf9ceda6f309b6279?inline=true)

4. Upon successful verification, you will be logged in.

## OTP Rules

1. Validity: 10 minutes
2. OTP is single-use
3. Generating a new OTP will invalidate any previously generated OTP

## Resend OTP

1. OTP can be resent after 60 seconds
2. Maximum 3 OTP requests allowed within 15 minutes

If the limit is exceeded:
1. If OTP generation limit is exceeded users will have to wait for the 15 minute window to complete.
2. Any active OTP is invalidated

## Verification Attempts

1. Maximum 5 incorrect OTP attempts (per OTP)
2. If exceeded, restart the login process

## MFA Access & Controls (Admin Only)

1. MFA is controlled at the admin level
![image](https://help.pricelabs.co/galleryDocuments/edbsn32dace7e5e8c9c1eef3fcde40c004bf8cfc6ffa5a7d13ab4869b9564d8dfb07b496410dd1a379e6e39542d4f1c023216?inline=true)
2. Enabling MFA applies to all users (admin + sub-users)
3. Disabling MFA removes it for all users
4. Setting is available under Advanced Settings
5. Only admins can enable or disable MFA
