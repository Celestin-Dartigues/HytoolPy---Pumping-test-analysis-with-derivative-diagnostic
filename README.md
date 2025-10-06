# HytoolPy---Pumping-test-analysis-with-derivative-diagnostic
This package is a translation of some of the functionality of the Matlab HYTOOL code developed by Philippe Renard (Renard, Philippe (2017). Hytool: an open source matlab toolbox for the interpretation of hydraulic tests using analytical solutions. Journal of Open Source Software, 2(19), 441, doi:10.21105/joss.00441) into Python. 

The model available are 
Agawarl (1970) for large diameter well with well bore storage and skin effect. The aquifer is confined and homogeneous.

Boulton (1963) model non-steady conditions near a pumped well in an unconfined aquifer.

Barker (1988) general radial flow model. 

Hantush-Jacob (1955) model for pumping tests in leaky aquifers.

Jacob straight-line method (Cooper & Jacob, 1946).

Papadopulos and Cooper (1967) solution for a pumping test in a large diameter well. The aquifer is confined and homogeneous.

Theis (1941) with various boundary conditions (constant head,..) for confined aquifer.

Warren and Root (1963) solution confined aquifer with double porosity.

It uses the derivative method to diagnose test curves and choose the right analytical solution. 
Bayesian fitting has been added to the initial code.
You can also plot different model to compare the different solutions.

This package contains analytical solutions used to describe groundwater flow around wells, and functions for importing, displaying, and fitting a model to the data. 
An example file is joined to the package to show the functionality.

You can install it '''pip install git+https://github.com/Celestin-Dartigues/Hytoolpy.git'''

The following point are on going to better the package :
1) More test
2) Had choice of the fitting function in the Streamlit package
3) Implementing Papadopoulos with constant head boundary
4) Implement slug test resolution
5) Implement step test 

