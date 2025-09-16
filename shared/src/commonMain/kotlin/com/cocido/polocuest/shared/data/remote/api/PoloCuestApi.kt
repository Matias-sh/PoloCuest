package com.cocido.polocuest.shared.data.remote.api

import com.cocido.polocuest.shared.data.remote.dto.*
import io.ktor.client.*
import io.ktor.client.call.*
import io.ktor.client.request.*
import io.ktor.http.*

class PoloCuestApi(private val httpClient: HttpClient) {

    suspend fun loginWithGoogle(idToken: String): AuthResponse {
        return httpClient.post("auth/google/") {
            contentType(ContentType.Application.Json)
            setBody(GoogleAuthRequest(idToken))
        }.body()
    }

    suspend fun getSectors(): List<SectorDto> {
        return httpClient.get("sectors/").body()
    }

    suspend fun getQuizBySector(sectorId: Long): QuizDto {
        return httpClient.get("sectors/$sectorId/quiz/").body()
    }

    suspend fun submitAttempt(attempt: AttemptRequest): AttemptResponse {
        return httpClient.post("attempts/") {
            contentType(ContentType.Application.Json)
            setBody(attempt)
        }.body()
    }

    suspend fun getLeaderboard(scope: String, sectorId: Long? = null): LeaderboardResponse {
        return httpClient.get("leaderboard/") {
            parameter("scope", scope)
            sectorId?.let { parameter("id", it) }
        }.body()
    }

    suspend fun getProfile(): UserDto {
        return httpClient.get("me/").body()
    }

    suspend fun refreshToken(refreshToken: String): AuthResponse {
        return httpClient.post("auth/refresh/") {
            contentType(ContentType.Application.Json)
            setBody(mapOf("refresh_token" to refreshToken))
        }.body()
    }
}