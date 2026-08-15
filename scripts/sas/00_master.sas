/* ========================================================================== *
   Clo-Author SAS driver
   Run from the repository root. Keep machine-specific libraries and WRDS
   credentials in local, untracked configuration files.
 * ========================================================================== */

options mprint mlogic symbolgen msglevel=i fullstimer;

filename _project ".";
%let project_root=%sysfunc(pathname(_project));
%put NOTE: Project root is &project_root.;
%put NOTE: SAS version is &sysvlong.;

/* Create a local log directory beneath the tracked quality_reports folder. */
options dlcreatedir;
libname _logs "quality_reports/logs";
libname _logs clear;

proc printto log="quality_reports/logs/sas_master.log" new;
run;

/* Optional machine-specific configuration; this file is ignored by Git. */
%macro include_local_config;
    %if %sysfunc(fileexist(scripts/sas/local_config.sas)) %then %do;
        %include "scripts/sas/local_config.sas";
    %end;
%mend include_local_config;
%include_local_config;

/* Recommended modular sequence. Uncomment files after creating them. */
/* %include "scripts/sas/10_extract.sas";  */
/* %include "scripts/sas/20_prepare.sas";  */
/* %include "scripts/sas/30_merge.sas";    */
/* %include "scripts/sas/40_export.sas";   */

/* Minimum checks expected in component programs:
   - verify merge-key uniqueness before joins;
   - report matched and unmatched observations;
   - check missingness, ranges, denominators, and date alignment;
   - use PROC COMPARE when variables should remain unchanged;
   - report observations and unique firms after material restrictions.
*/

proc printto;
run;

filename _project clear;
