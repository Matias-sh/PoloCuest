# PoloCuest

Aplicación móvil multiplataforma (Android/iOS) para el evento del Polo Científico y Tecnológico de Formosa. Los visitantes escanean códigos QR en diferentes sectores para acceder a quizzes educativos con sistema de puntuación y leaderboards.

## 🚀 Inicio Rápido (10 minutos)

### 1. Clonar y configurar

```bash
git clone <repo-url>
cd PoloCuest
```

### 2. Backend (Django + PostgreSQL)

```bash
# Copiar variables de entorno
cp backend/.env.example backend/.env

# Editar backend/.env con tu configuración:
# - GOOGLE_OAUTH2_CLIENT_ID=tu-google-client-id
# - SECRET_KEY=tu-secret-key
# - JWT_SECRET_KEY=tu-jwt-secret

# Levantar backend con Docker
docker-compose up -d

# Ejecutar migraciones y seed data (desde directorio backend/)
cd backend
make migrate
make seed
make qrs
```

### 3. Configurar Google Sign-In

#### Android
1. Ir a [Google Cloud Console](https://console.cloud.google.com/)
2. Crear/seleccionar proyecto
3. Habilitar Google Sign-In API
4. Crear credencial OAuth 2.0 para Android
5. Copiar `WEB_CLIENT_ID` en `local.properties`:
```properties
WEB_CLIENT_ID=tu-web-client-id.apps.googleusercontent.com
```

#### iOS
1. Agregar GoogleService-Info.plist al proyecto
2. Configurar URL schemes en Info.plist

### 4. Ejecutar aplicaciones

#### Android
```bash
./gradlew :composeApp:installDebug
```

#### iOS
```bash
cd iosApp
open iosApp.xcodeproj
```

### 5. Probar

- Backend API: http://localhost:8000/api/docs/
- Admin: http://localhost:8000/admin/ (crear superuser)
- Aplicación móvil: escanear QRs generados en `backend/qrs/`

## 📱 Características

- **Multiplataforma**: Android nativo + iOS nativo con Kotlin Multiplatform
- **Google Sign-In**: Autenticación con cuenta Google
- **QR Scanner**: Cámara nativa para escanear códigos QR
- **Deep Links**: URLs universales https://polocuest.app/s/{slug}
- **Offline-First**: Cache local con SQLDelight, sincronización automática
- **Leaderboards**: Global y por sector
- **Sistema de puntos**: Basado en aciertos + bonus por tiempo

## 🏗️ Arquitectura

```
PoloCuest/
├── shared/                 # Kotlin Multiplatform - lógica compartida
│   ├── domain/            # Modelos, casos de uso, repositorios
│   ├── data/              # APIs, base de datos local, mappers
│   └── di/                # Inyección de dependencias (Koin)
├── composeApp/            # App Android (Compose Multiplatform)
├── iosApp/                # App iOS (SwiftUI + Compose bridge)
├── backend/               # Django + DRF + PostgreSQL
│   ├── quiz/              # App principal con modelos y APIs
│   └── management/        # Commands para seed data y QRs
└── docs/                  # Documentación y specs OpenAPI
```

## 🔧 Desarrollo

### Requisitos
- Android Studio con KMP plugin
- Xcode 15+ (para iOS)
- Docker & Docker Compose
- Python 3.11+

### Comandos útiles

```bash
# Backend (desde directorio backend/)
make up          # Levantar servicios
make migrate     # Ejecutar migraciones
make seed        # Cargar datos de ejemplo
make qrs         # Generar códigos QR

# Mobile (desde directorio raíz)
./gradlew shared:build                    # Compilar shared module
./gradlew composeApp:installDebug         # Instalar Android debug
./gradlew composeApp:assembleRelease      # APK release
```

## 📚 APIs Principales

### Autenticación
```http
POST /api/auth/google/
Content-Type: application/json
{
  "id_token": "google-id-token"
}
```

### Sectores y Quiz
```http
GET /api/sectors/
GET /api/sectors/{id}/quiz/
Authorization: Bearer jwt-token
```

### Leaderboard
```http
GET /api/leaderboard/?scope=global
GET /api/leaderboard/?scope=sector&id=1
Authorization: Bearer jwt-token
```

## 🧪 Testing

```bash
# Backend
cd backend && make test

# Android
./gradlew shared:testDebugUnitTest
./gradlew composeApp:testDebugUnitTest
```

## 📦 Build & Deploy

### Android
```bash
./gradlew assembleRelease
```

### iOS
Abrir `iosApp/iosApp.xcodeproj` en Xcode y usar Archive.

### Backend
```bash
docker-compose -f docker-compose.prod.yml up -d
```

---

**PoloCuest** - Desarrollado para el Polo Científico y Tecnológico de Formosa