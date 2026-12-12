+++
title = "LemricFit privacy policy"
linkTitle = "Privacy policy"
url = "/en/projects/lemricfit/privacy/"
description = "How LemricFit handles workout data, GPS routes, health integrations, device permissions, encrypted backups and your privacy rights."
date = 2026-07-17T12:00:00+02:00
lastmod = 2026-12-12
type = "page"
toc = true
+++

**Effective from July 17, 2026**

This policy explains what data the **LemricFit** mobile application (the “App”) processes and how it protects that data. It reflects the App’s local-first design. Workout data stays on your device without a mandatory cloud account or an application server.

## 1. Data controller

To the extent that the App or related services process personal data beyond your exclusive control on your device, the controller under Regulation (EU) 2016/679 of the European Parliament and of the Council of April 27, 2016 (GDPR) is **Dominik Labudziński**. For privacy matters, contact **dominik@labudzinski.com**.

In practice, most workout and profile data is stored exclusively in the encrypted App database on your device. The controller does not maintain mandatory LemricFit cloud accounts or a central database of users’ workouts.

## 2. Local-first design

1. You do not need to register with the App provider or sign in to a LemricFit server.
2. The encrypted database on your device is the primary source for workouts, GPS routes, sensor readings, goals, records and settings.
3. The App has no social features, clubs or social synchronization between users.
4. Network features are limited to specific purposes, including maps, weather, geocoding, optional diagnostics and optional backups to the operating system provider’s cloud. Details follow below.

## 3. Data processed

### 3.1. Data stored on your device

Depending on the features you use, the App may store the following locally.

- **Profile** — display name, local path to your profile picture, weight, height, birth year, units, weekly goals and maximum and resting heart rate.
- **Workouts** — activity type, duration, distance, pace or speed, status such as paused, summaries and splits.
- **Location and routes** — GPS coordinates, altitude, accuracy and timestamps during and after recording.
- **Sensors** — heart rate, cadence and power readings from Bluetooth Low Energy devices, plus local motion readings including step counts.
- **Optional health data** — information read from or written to Apple Health on iOS or Health Connect on Android under the permissions you grant.
- **Media** — local photos added to your profile or activities.
- **Activity conditions** — a place name obtained by geocoding, temperature and a weather description recorded when a workout ends.
- **Security** — the hash of your App lock PIN, a 12-word recovery phrase stored using the App’s security mechanisms, and the database encryption key (DEK) in Keychain on iOS or macOS or Keystore on Android.
- **Backups** — encrypted database copies without the DEK in the local backup directory and optionally in the cloud as described below.
- **Settings and technical logs** — preferences and local integrity and synchronization records. Diagnostic logs do not include plaintext coordinates.

Basic workout features do not require your email address, phone number or payment information.

### 3.2. When data leaves your device

- **Android maps** use Google Maps SDK and map tile requests according to the system configuration and API key.
- **iOS and macOS maps** use Apple MapKit through the operating system.
- **Place names** at the end of a workout use coordinates sent to the platform’s geocoding API.
- **Weather** at the end of a workout uses latitude and longitude sent to Open Meteo.
- **Apple Health or Health Connect** receive workouts, heart rate and related data types you authorize. Data stays in your chosen ecosystem.
- **iOS cloud backup** stores an encrypted backup without the DEK in the App’s iCloud Drive space if you have enabled iCloud.
- **Android backup** saves an encrypted copy without the DEK locally and, if you choose to connect a Google account, in Google Drive’s app data folder.
- **Optional crash diagnostics** send error events to Sentry only in builds with a DSN enabled. Sensitive fields are removed or masked first. Identifying personal data is not sent by default.
- **Manual sharing** sends files or content you select, such as a summary, photo or recovery key, to the app or service you choose in the system share sheet.

The App does not sell user data or display behaviorally targeted advertising.

## 4. Purposes and legal bases

- **Local features** such as workout recording, maps, statistics, goals and PIN lock rely on performance of the agreement to use the App or provision of a service you request under Article 6(1)(b) GDPR. For health and location data, consent is given through system permissions under Articles 6(1)(a) and 9(2)(a) GDPR where applicable.
- **Saving workouts to Apple Health or Health Connect** relies on your consent in that system.
- **Weather and place names** rely on a legitimate interest in enriching the local workout summary under Article 6(1)(f) GDPR or your consent when using a location feature. Coordinates for these requests are sent solely for this purpose.
- **Maps** require processing to display the route or browse the map. Google Maps SDK terms also apply on Android.
- **iCloud and Google Drive backups** depend on your choice to enable iCloud or connect a Google account in backup settings.
- **Sentry diagnostics**, where enabled, rely on a legitimate interest in App stability under Article 6(1)(f) GDPR, with sensitive data removed or masked.

You may withdraw location, Bluetooth, health, motion, camera, notification and biometric permissions in system settings at any time. This may prevent individual features from working.

## 5. Operating system permissions

The App requests access only to features it needs.

- **Location**, including background access, records your GPS route while the screen is locked.
- **Bluetooth** connects heart rate, cadence and power sensors.
- **Motion and activity recognition** support workout start suggestions and automatic pausing.
- **Health** allows reading and writing selected workout data through Apple Health or Health Connect.
- **Camera and photos** support profile and activity images.
- **Notifications** show workout status, including the Android foreground service notification and iOS Live Activity.
- **Biometrics** unlock the App with Face ID or a fingerprint alongside the PIN feature.

If you decline permission, the corresponding feature will be unavailable or limited.

## 6. Encryption, backups and security

1. The workout database is encrypted. The DEK is stored in Apple Keychain or Android Keystore and is excluded from backup files.
2. Without the device key or a valid recovery key if configured, a third party cannot practically use a backup.
3. The App lock uses a PIN and optional biometrics to protect App content on an unlocked device.
4. Diagnostic logs are scrubbed of sensitive information. Coordinates, heart rate, PIN, DEK and recovery phrase are not intentionally sent to Sentry in plaintext.
5. The App disables Android Auto Backup for its content to prevent automatic extraction of the encrypted database through the system provider’s backup mechanism in the default configuration.
6. You can delete all local data in the App. This covers the database, keys, PIN and App-managed backups locally and, where accessible, in the cloud.

## 7. Retention

- Local data remains until you delete it, uninstall the App or use the delete-all function. System or cloud backups outside the App may remain beyond the controller’s full control.
- Encrypted local and cloud backups remain until you delete them or clear the relevant storage or account in iCloud or Google Drive.
- Apple Health and Health Connect data is subject to Apple’s or Google’s policies, settings and your choices.
- Open Meteo and map providers process requests under their own policies. The controller does not keep an archive of those requests.

## 8. Recipients and processing by third parties

The controller does not sell data. Possible recipients are limited to the following.

- Apple and Google for maps, health, biometrics, notifications, iCloud and Google Drive.
- Open Meteo for individual weather queries.
- Sentry only in App builds with diagnostics enabled.
- People or services you select when sharing content manually.

These providers’ terms and privacy policies also apply.

## 9. Transfers outside the European Economic Area

Providers including Google, Apple, Sentry and Open Meteo may process data on servers outside the EEA. Transfers rely on mechanisms provided for in the GDPR, including standard contractual clauses or adequacy decisions depending on the provider and current law. Using maps, weather, health integrations, Drive, iCloud or optional Sentry means accepting this risk to the extent necessary for the feature to work.

## 10. Your rights

Where the controller processes your personal data, you have the following rights as applicable under the GDPR.

- Access and correct your data.
- Request erasure (the right to be forgotten) or restriction of processing.
- Request portability, in practice by exporting or sharing local content and deleting data in the App.
- Object to processing based on Article 6(1)(f) GDPR.
- Withdraw consent at any time without affecting the lawfulness of processing before withdrawal.
- Lodge a complaint with the President of the Polish Personal Data Protection Office, ul. Stawki 2, 00-193 Warsaw, Poland.

Because most data is only on your device, the most effective way to erase it is to delete all local data in App settings, uninstall the App, then remove permissions and data in Apple Health, Health Connect, iCloud or Google Drive as needed.

For matters requiring action by the controller, such as optional Sentry data, use the address in section 1.

## 11. Children

The App is not directed at children under 16. The controller does not knowingly collect children’s data. If such collection comes to light, the controller will delete any such data under their control.

## 12. Automated decisions with legal effects

The App does not make automated decisions with legal effects under Article 22 GDPR. Workout suggestions, activity classification and training statistics are local aids.

## 13. Changes to this policy

Changes in functionality, integrations or applicable law may require an update. The revised policy will be published with its effective date. For significant changes, the controller will try to notify users in the App or in App Store or Google Play materials where possible without requiring a cloud account.

## 14. Contact

For privacy questions, email **dominik@labudzinski.com**.

*This document is for information only. It describes LemricFit as of the effective date above and does not constitute legal advice.*
