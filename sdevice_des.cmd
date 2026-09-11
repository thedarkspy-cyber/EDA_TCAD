#define tend 1
#define Vg @G@

File {
    Grid= "@tdr@"
    Plot= "@tdrdat@"
    Current= "@plot@"
    Output= "@log@"
    Parameter= "@parameter@"
}

Electrode {
   { Name="source"    Voltage=0.0 }
   { Name="drain"     Voltage= 0.4}
   { Name="gate"      Voltage=(0 at 0, Vg at tend)}

}

Physics {

   AreaFactor = 1.0

   Fermi

   Mobility (
      DopingDependence
      Enormal
      HighFieldSaturation( GradQuasiFermi )
   )

   Recombination (
      SRH( DopingDependence TempDependence )
      Auger
   )

   EffectiveIntrinsicDensity( OldSlotboom )
}
Physics(RegionInterface = "R.GateOx/R.Substrate"){ Traps(FixedCharge Conc =1.9149e10 ) }

Plot {
   eDensity hDensity
   eCurrent/Vector hCurrent/Vector
   ElectricField/Vector Potential SpaceCharge
   Doping DonorConcentration AcceptorConcentration
   eMobility hMobility
   eQuasiFermi hQuasiFermi
   ConductionBandEnergy ValenceBandEnergy
}
Math {
*  Direct sparse solve. Fastest and most robust at this mesh size (<50k nodes).
*  For a much finer mesh switch to: Method=ILS(set=1)
   Method     = Super
   Number_of_Threads = 4

*  Extrapolate the next bias point from the previous two: usually halves the
*  Newton iterations on a smooth sweep.
   Extrapolate
   Derivatives
   RelErrControl
   Digits     = 5
   ErrRef(electron) = 1e8
   ErrRef(hole)     = 1e8
   Iterations = 15000
   Notdamped  = 50000
   CDensityMin      = 1e-20
   ExitOnFailure
}

Solve {
    Coupled(Iterations= 1000000 LineSearchDamping= 1e-2) { Poisson }
    Coupled(Iterations= 100000) { Poisson Electron Hole }
    
    NewCurrentPrefix = "IdVg_"
    Transient (
        InitialTime= 0 FinalTime= tend  
        InitialStep= @<tend*1e-5/abs(Vg)>@ MinStep = @<tend*1e-14>@ Maxstep= @<tend*0.01>@ 
        Increment= 1.5 Decrement= 2
    ) { coupled { Poisson Electron Hole } }
    System ("rm n@node@_des.plt")   
}
