# Keep kotlinx.serialization metadata for the catalog and navigation route classes.
-keepattributes *Annotation*, InnerClasses
-keep,includedescriptorclasses class com.example.gamelauncher.**$$serializer { *; }
-keepclassmembers class com.example.gamelauncher.** {
    *** Companion;
}
