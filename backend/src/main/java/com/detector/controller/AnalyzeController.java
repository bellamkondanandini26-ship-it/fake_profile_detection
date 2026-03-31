package com.detector.controller;

import com.detector.dto.AnalyzeRequest;
import com.detector.dto.AnalyzeResponse;
import com.detector.service.AnalysisService;
import jakarta.validation.Valid;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class AnalyzeController {

    private static final Logger logger = LoggerFactory.getLogger(AnalyzeController.class);
    private final AnalysisService analysisService;

    public AnalyzeController(AnalysisService analysisService) {
        this.analysisService = analysisService;
    }

    @PostMapping("/analyze")
    public ResponseEntity<AnalyzeResponse> analyze(@Valid @RequestBody AnalyzeRequest request) {
        logger.info("Received analyze request for URL: {}", request.getUrl());

        AnalyzeResponse response = analysisService.analyzeProfile(request.getUrl());

        return ResponseEntity.ok(response);
    }
}
