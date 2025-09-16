# Add project specific ProGuard rules here.

# Keep Ktor classes
-keep class io.ktor.** { *; }
-keepclassmembers class io.ktor.** { *; }

# Keep Koin classes
-keep class org.koin.** { *; }
-keepclassmembers class org.koin.** { *; }

# Keep serialization
-keepattributes *Annotation*, InnerClasses
-dontnote kotlinx.serialization.AnnotationsKt

# Keep SQLDelight generated classes
-keep class com.cocido.polocuest.shared.database.** { *; }

# Keep Google Play Services
-keep class com.google.android.gms.** { *; }
-dontwarn com.google.android.gms.**

# Keep model classes
-keep class com.cocido.polocuest.shared.domain.model.** { *; }