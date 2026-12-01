package tn.esprit.autoloc.autolocapi.config;

import lombok.extern.slf4j.Slf4j;
import org.aspectj.lang.JoinPoint;
import org.aspectj.lang.annotation.After;
import org.aspectj.lang.annotation.Aspect;
import org.aspectj.lang.annotation.Before;
import org.springframework.stereotype.Component;

import java.util.Arrays;

@Aspect
@Component
@Slf4j
public class LoggingAspect {

    @Before("execution(* tn.esprit.autoloc.autolocapi.service.*.*(..))")
    public void logBefore(JoinPoint joinPoint) {
        log.info("Methode : " + joinPoint.getSignature().getName());
        log.info("Parametres : " + Arrays.toString(joinPoint.getArgs()));
    }

    @After("execution(* tn.esprit.autoloc.autolocapi.service.*.*(..))")
    public void logAfter(JoinPoint joinPoint) {
        log.info("Fin de la methode : " + joinPoint.getSignature().getName());
    }
}
