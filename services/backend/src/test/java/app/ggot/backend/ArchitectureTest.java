package app.ggot.backend;

import com.tngtech.archunit.core.importer.ClassFileImporter;
import com.tngtech.archunit.core.importer.ImportOption;
import org.junit.jupiter.api.Test;

import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.noClasses;
import static com.tngtech.archunit.library.dependencies.SlicesRuleDefinition.slices;

class ArchitectureTest {
    @Test
    void backendPackagesHaveNoCyclesOrDependenciesOnTheEntrypoint() {
        var classes = new ClassFileImporter()
            .withImportOption(ImportOption.Predefined.DO_NOT_INCLUDE_TESTS)
            .importPackages("app.ggot.backend");
        slices().matching("app.ggot.backend.(*)..").should().beFreeOfCycles().check(classes);
        noClasses().that().resideInAPackage("app.ggot.backend..")
            .and().areNotAssignableTo(GgotApplication.class)
            .should().dependOnClassesThat().areAssignableTo(GgotApplication.class).check(classes);
    }
}
