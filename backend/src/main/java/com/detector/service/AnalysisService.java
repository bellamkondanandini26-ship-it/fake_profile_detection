package com.detector.service;

import com.detector.dto.AnalyzeResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.web.reactive.function.client.WebClient;
import org.springframework.web.reactive.function.client.WebClientResponseException;
import reactor.core.publisher.Mono;

import java.time.Duration;
import java.util.Map;

@Service
public class AnalysisService {

    private static final Logger logger = LoggerFactory.getLogger(AnalysisService.class);
    private final WebClient webClient;

    public AnalysisService(WebClient webClient) {
        this.webClient = webClient;
    }

    /**
     * Send the Instagram URL to the Python ML service and return the analysis result.
     */
    public AnalyzeResponse analyzeProfile(String url) {
        logger.info("Sending analysis request to Python service for URL: {}", url);

        try {
            AnalyzeResponse response = webClient
                    .post()
                    .uri("/analyze")
                    .bodyValue(Map.of("url", url))
                    .retrieve()
                    .bodyToMono(AnalyzeResponse.class)
                    .timeout(Duration.ofSeconds(60))
                    .block();

            if (response == null) {
                throw new RuntimeException("Received null response from ML service");
            }

            logger.info("Analysis complete for @{}: {} ({}%)",
                    response.getUsername(), response.getPrediction(), response.getConfidence());

            return response;

        } catch (WebClientResponseException e) {
            logger.error("ML service returned error: {} - {}", e.getStatusCode(), e.getResponseBodyAsString());
            throw new RuntimeException("ML service error: " + e.getResponseBodyAsString());
        } catch (Exception e) {
            logger.error("Failed to communicate with ML service: {}", e.getMessage());
            throw new RuntimeException("Failed to analyze profile. ML service unavailable: " + e.getMessage());
        }
    }
}
